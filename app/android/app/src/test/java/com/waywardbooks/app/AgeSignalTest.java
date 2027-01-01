package com.waywardbooks.app;

import static org.junit.Assert.assertEquals;

import android.app.Activity;
import android.os.Looper;
import com.google.android.gms.tasks.Task;
import com.google.android.play.agesignals.AgeSignalsAccessRequest;
import com.google.android.play.agesignals.AgeSignalsAccessResult;
import com.google.android.play.agesignals.AgeSignalsException;
import com.google.android.play.agesignals.AgeSignalsManager;
import com.google.android.play.agesignals.AgeSignalsRequest;
import com.google.android.play.agesignals.AgeSignalsResult;
import com.google.android.play.agesignals.ApplicableAgeFeaturesRequest;
import com.google.android.play.agesignals.ApplicableAgeFeaturesResult;
import com.google.android.play.agesignals.model.AgeSignalsErrorCode;
import com.google.android.play.agesignals.model.AgeSignalsStatus;
import com.google.android.play.agesignals.model.ApplicableAgeFeature;
import com.google.android.play.agesignals.testing.FakeAgeSignalsManager;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Set;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.Robolectric;
import org.robolectric.RobolectricTestRunner;
import org.robolectric.Shadows;
import org.robolectric.annotation.Config;

/** AgeSignal with Google's own FakeAgeSignalsManager. Run: cd app/android && ./gradlew :app:testDebugUnitTest */
@RunWith(RobolectricTestRunner.class)
@Config(sdk = 34, manifest = Config.NONE)
public class AgeSignalTest {

    private final FakeAgeSignalsManager google = new FakeAgeSignalsManager();
    private final List<String> asked = new ArrayList<>();
    private Activity activity;

    /** The fake, with a note of every question the app puts to Google Play. */
    private final AgeSignalsManager spy = new AgeSignalsManager() {
        @Override
        public Task<ApplicableAgeFeaturesResult> getApplicableAgeFeatures(ApplicableAgeFeaturesRequest r) {
            asked.add("features");
            return google.getApplicableAgeFeatures(r);
        }

        @Override
        public Task<AgeSignalsAccessResult> requestAgeSignalsAccess(AgeSignalsAccessRequest r) {
            asked.add("access");
            return google.requestAgeSignalsAccess(r);
        }

        @Override
        public Task<AgeSignalsResult> checkAgeSignals(AgeSignalsRequest r) {
            asked.add("range");
            return google.checkAgeSignals(r);
        }
    };

    @Before
    public void setUp() {
        activity = Robolectric.buildActivity(Activity.class).get();
    }

    private void law(boolean applies) {
        Set<Integer> f = applies ? Collections.singleton(ApplicableAgeFeature.MANDATORY_SHARING) : Collections.emptySet();
        google.setNextApplicableAgeFeaturesResult(ApplicableAgeFeaturesResult.builder().setFeatures(f).build());
    }

    private void access(int status) {
        google.setNextAgeSignalsAccessResult(AgeSignalsAccessResult.builder().setAgeSignalsStatus(status).build());
    }

    private void range(Integer lower, Integer upper) {
        google.setNextAgeSignalsResult(AgeSignalsResult.builder().setAgeLower(lower).setAgeUpper(upper).build());
    }

    private String check() {
        List<String> out = new ArrayList<>();
        AgeSignal.check(spy, activity, (s, lower, upper, error) -> out.add(s + " " + lower + " " + upper + " " + error));
        Shadows.shadowOf(Looper.getMainLooper()).idle();
        assertEquals("one answer", 1, out.size());
        return out.get(0);
    }

    @Test
    public void noLaw_nothingMoreIsAsked() {
        law(false);
        assertEquals("none null null 0", check());
        assertEquals(Collections.singletonList("features"), asked);
    }

    @Test
    public void lawAndUnder13() {
        law(true);
        access(AgeSignalsStatus.SHARED);
        range(0, 12);
        assertEquals("shared 0 12 0", check());
    }

    @Test
    public void lawAndTeen() {
        law(true);
        access(AgeSignalsStatus.SHARED);
        range(13, 15);
        assertEquals("shared 13 15 0", check());
    }

    @Test
    public void lawAndAdult() {
        law(true);
        access(AgeSignalsStatus.SHARED);
        range(18, null);
        assertEquals("shared 18 null 0", check());
        assertEquals(java.util.Arrays.asList("features", "access", "range"), asked);
    }

    @Test
    public void lawButNotVerified_theRangeIsNotAsked() {
        law(true);
        access(AgeSignalsStatus.VERIFICATION_REQUIRED);
        assertEquals("unknown null null 0", check());
        assertEquals(java.util.Arrays.asList("features", "access"), asked);
    }

    @Test
    public void lawButNotShared() {
        law(true);
        access(AgeSignalsStatus.NOT_SHARED);
        assertEquals("unknown null null 0", check());
    }

    @Test
    public void sharedWithoutARange() {
        law(true);
        access(AgeSignalsStatus.SHARED);
        range(null, null);
        assertEquals("unknown null null 0", check());
    }

    @Test
    public void offlineAtTheFirstQuestion() {
        google.setNextApplicableAgeFeaturesException(new AgeSignalsException(AgeSignalsErrorCode.NETWORK_ERROR));
        assertEquals("error null null " + AgeSignalsErrorCode.NETWORK_ERROR, check());
    }

    @Test
    public void errorHalfway() {
        law(true);
        google.setNextRequestAgeSignalsAccessException(new AgeSignalsException(AgeSignalsErrorCode.PLAY_STORE_VERSION_OUTDATED));
        assertEquals("error null null " + AgeSignalsErrorCode.PLAY_STORE_VERSION_OUTDATED, check());
    }

    @Test
    public void errorAtTheLastQuestion() {
        law(true);
        access(AgeSignalsStatus.SHARED);
        google.setNextAgeSignalsException(new AgeSignalsException(AgeSignalsErrorCode.CLIENT_TRANSIENT_ERROR));
        assertEquals("error null null " + AgeSignalsErrorCode.CLIENT_TRANSIENT_ERROR, check());
    }

    @Test
    public void answerForTheApp() throws Exception {
        assertEquals("{\"status\":\"shared\",\"lower\":13,\"upper\":15}", AgeSignalsPlugin.json("shared", 13, 15, 0).toString());
        assertEquals("{\"status\":\"shared\",\"lower\":18}", AgeSignalsPlugin.json("shared", 18, null, 0).toString());
        assertEquals("{\"status\":\"error\",\"error\":-3}", AgeSignalsPlugin.json("error", null, null, -3).toString());
    }
}

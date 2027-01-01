package com.waywardbooks.app;

import android.app.Activity;
import com.google.android.play.agesignals.AgeSignalsAccessRequest;
import com.google.android.play.agesignals.AgeSignalsException;
import com.google.android.play.agesignals.AgeSignalsManager;
import com.google.android.play.agesignals.AgeSignalsRequest;
import com.google.android.play.agesignals.ApplicableAgeFeaturesRequest;
import com.google.android.play.agesignals.model.AgeSignalsErrorCode;
import com.google.android.play.agesignals.model.AgeSignalsStatus;
import com.google.android.play.agesignals.model.ApplicableAgeFeature;

/**
 * Asks Google Play for the reader's age range, but only where a law says an app must ask (California and Brazil since January
 * 2027, and Texas). Google Play knows where that is: for every other reader getApplicableAgeFeatures() is empty and we stop there, so
 * nobody else ever sees a question.
 *
 * The answer is one of:
 *   none     no such law for this reader
 *   shared   lower and upper hold the age range (upper is null for the highest range, 18 and over)
 *   unknown  the law applies, but Google Play has no age for this reader (not shared, or not verified yet)
 *   error    no answer; error holds Google's code (offline, Play Store too old, ...)
 */
final class AgeSignal {

    interface Done {
        void result(String status, Integer lower, Integer upper, int error);
    }

    private AgeSignal() {}

    static void check(AgeSignalsManager manager, Activity activity, Done done) {
        try {
            manager
                .getApplicableAgeFeatures(ApplicableAgeFeaturesRequest.builder().build())
                .addOnSuccessListener(r -> {
                    if (r.features().contains(ApplicableAgeFeature.MANDATORY_SHARING)) access(manager, activity, done);
                    else done.result("none", null, null, 0);
                })
                .addOnFailureListener(e -> fail(e, done));
        } catch (RuntimeException e) {
            fail(e, done);
        }
    }

    private static void access(AgeSignalsManager manager, Activity activity, Done done) {
        try {
            manager
                .requestAgeSignalsAccess(AgeSignalsAccessRequest.builder().setActivity(activity).build())
                .addOnSuccessListener(r -> {
                    Integer status = r.ageSignalsStatus();
                    if (status != null && status == AgeSignalsStatus.SHARED) range(manager, done);
                    else done.result("unknown", null, null, 0);
                })
                .addOnFailureListener(e -> fail(e, done));
        } catch (RuntimeException e) {
            fail(e, done);
        }
    }

    private static void range(AgeSignalsManager manager, Done done) {
        try {
            manager
                .checkAgeSignals(AgeSignalsRequest.builder().build())
                .addOnSuccessListener(r -> {
                    if (r.ageLower() == null && r.ageUpper() == null) done.result("unknown", null, null, 0);
                    else done.result("shared", r.ageLower(), r.ageUpper(), 0);
                })
                .addOnFailureListener(e -> fail(e, done));
        } catch (RuntimeException e) {
            fail(e, done);
        }
    }

    private static void fail(Exception e, Done done) {
        done.result("error", null, null, e instanceof AgeSignalsException ? ((AgeSignalsException) e).getErrorCode() : AgeSignalsErrorCode.INTERNAL_ERROR);
    }
}

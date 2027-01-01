package com.waywardbooks.app;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.google.android.play.agesignals.AgeSignalsManager;
import com.google.android.play.agesignals.AgeSignalsManagerFactory;

/** AgeSignals.check() for store.js. It always answers and never throws: { status, lower?, upper?, error? }, see AgeSignal. */
@CapacitorPlugin(name = "AgeSignals")
public class AgeSignalsPlugin extends Plugin {

    @PluginMethod
    public void check(PluginCall call) {
        getBridge().executeOnMainThread(() -> {
            AgeSignalsManager manager;
            try {
                manager = AgeSignalsManagerFactory.create(getContext());
            } catch (RuntimeException | LinkageError e) {
                answer(call, "error", null, null, -100);
                return;
            }
            AgeSignal.check(manager, getActivity(), (status, lower, upper, error) -> answer(call, status, lower, upper, error));
        });
    }

    static JSObject json(String status, Integer lower, Integer upper, int error) {
        JSObject o = new JSObject();
        o.put("status", status);
        if (lower != null) o.put("lower", lower.intValue());
        if (upper != null) o.put("upper", upper.intValue());
        if (error != 0) o.put("error", error);
        return o;
    }

    private void answer(PluginCall call, String status, Integer lower, Integer upper, int error) {
        call.resolve(json(status, lower, upper, error));
    }
}

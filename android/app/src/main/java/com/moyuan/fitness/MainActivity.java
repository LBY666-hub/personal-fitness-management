package com.moyuan.fitness;

import android.os.Bundle;
import android.os.Build;
import android.webkit.ValueCallback;
import android.webkit.WebView;
import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;
import androidx.activity.EdgeToEdge;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
        if (getBridge() != null && getBridge().getWebView() != null) {
            getBridge().getWebView().addJavascriptInterface(new NativeExport(this), "KeliNative");
        }
        if (Build.VERSION.SDK_INT >= 33) {
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(
                OnBackInvokedDispatcher.PRIORITY_DEFAULT,
                new OnBackInvokedCallback() {
                    @Override
                    public void onBackInvoked() {
                        dispatchBackToWeb();
                    }
                }
            );
        }
    }

    private void fallbackBack() {
        finish();
    }

    /**
     * Route hardware back through the same in-page navigation state machine as the
     * HTML prototype. Closing modals, returning to the previous page and the
     * double-back root hint are handled by __KELI_BACK_HANDLER__.
     */
    @Override
    public void onBackPressed() {
        dispatchBackToWeb();
    }

    private void dispatchBackToWeb() {
        WebView webView = getBridge() != null ? getBridge().getWebView() : null;
        if (webView == null) {
            fallbackBack();
            return;
        }
        webView.evaluateJavascript(
            "(function(){try{return !!(window.__KELI_BACK_HANDLER__ && window.__KELI_BACK_HANDLER__());}catch(e){return false;}})()",
            new ValueCallback<String>() {
                @Override
                public void onReceiveValue(String value) {
                    if (!"true".equals(value)) {
                        fallbackBack();
                    }
                }
            }
        );
    }
}

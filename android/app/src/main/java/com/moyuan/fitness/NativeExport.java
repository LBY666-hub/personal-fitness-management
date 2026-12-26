package com.moyuan.fitness;

import android.Manifest;
import android.app.Activity;
import android.content.ContentResolver;
import android.content.ContentValues;
import android.content.Context;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.os.Environment;
import android.provider.MediaStore;
import android.webkit.JavascriptInterface;

import androidx.core.app.ActivityCompat;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

/**
 * Small bridge exposed to the web layer as window.KeliNative.
 * It saves a JSON backup into the shared Downloads collection so that the
 * user can find it with the system Files app and copy it to another phone.
 */
public class NativeExport {

    private final Activity activity;
    private final Context context;
    private static final int NOTIFICATION_REQUEST_CODE = 7302;

    public NativeExport(Activity activity) {
        this.activity = activity;
        this.context = activity.getApplicationContext();
    }

    @JavascriptInterface
    public String saveJson(String filename, String json) {
        String safeName = (filename == null || filename.trim().isEmpty()) ? "keli-backup.json" : filename.trim();
        safeName = safeName.replaceAll("[\\\\/:*?\"<>|]", "_");
        if (!safeName.toLowerCase().endsWith(".json")) {
            safeName += ".json";
        }
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                ContentResolver resolver = context.getContentResolver();
                ContentValues values = new ContentValues();
                values.put(MediaStore.MediaColumns.DISPLAY_NAME, safeName);
                values.put(MediaStore.MediaColumns.MIME_TYPE, "application/json");
                values.put(MediaStore.MediaColumns.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS + "/可练");
                values.put(MediaStore.MediaColumns.IS_PENDING, 1);

                Uri uri = resolver.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values);
                if (uri == null) {
                    return "ERR:系统没有返回可写入的位置";
                }
                try (OutputStream out = resolver.openOutputStream(uri)) {
                    if (out == null) {
                        resolver.delete(uri, null, null);
                        return "ERR:无法打开输出文件";
                    }
                    out.write(json.getBytes(StandardCharsets.UTF_8));
                    out.flush();
                } catch (Exception e) {
                    resolver.delete(uri, null, null);
                    return "ERR:" + e.getMessage();
                }

                ContentValues done = new ContentValues();
                done.put(MediaStore.MediaColumns.IS_PENDING, 0);
                resolver.update(uri, done, null, null);
                return "OK:Download/可练/" + safeName;
            }

            File base = context.getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS);
            File dir = new File(base, "可练");
            if (!dir.exists() && !dir.mkdirs()) {
                return "ERR:无法创建备份目录";
            }
            File file = new File(dir, safeName);
            try (FileOutputStream out = new FileOutputStream(file)) {
                out.write(json.getBytes(StandardCharsets.UTF_8));
            }
            return "OK:" + file.getAbsolutePath();
        } catch (Exception e) {
            return "ERR:" + e.getMessage();
        }
    }

    /**
     * Used only after the in-page back handler reaches a tab root and the user
     * presses back a second time. It moves the app to the background instead of
     * calling finish(), so task state is preserved.
     */
    @JavascriptInterface
    public void exitApp() {
        activity.runOnUiThread(new Runnable() {
            @Override
            public void run() {
                activity.moveTaskToBack(true);
            }
        });
    }

    @JavascriptInterface
    public void scheduleRestTimer(long endAtMillis, int totalSeconds) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU
                && ActivityCompat.checkSelfPermission(activity, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            activity.runOnUiThread(() -> ActivityCompat.requestPermissions(
                    activity,
                    new String[]{Manifest.permission.POST_NOTIFICATIONS},
                    NOTIFICATION_REQUEST_CODE
            ));
        }
        RestTimerAlarm.schedule(context, endAtMillis, totalSeconds);
    }

    @JavascriptInterface
    public void cancelRestTimer() {
        RestTimerAlarm.cancel(context);
    }
}

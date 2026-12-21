package com.moyuan.fitness;

import android.app.AlarmManager;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.graphics.Color;
import android.os.Build;

/**
 * Schedules a single wake-up alarm for the end of the rest timer.
 * The alarm is delivered by RestTimerReceiver, which posts a local notification.
 * It still works when the WebView is paused, the screen is off, or the app is in the background.
 */
final class RestTimerAlarm {

    static final int NOTIFICATION_ID = 7301;
    static final int ALARM_REQUEST_CODE = 7301;
    static final String CHANNEL_ID = "rest_timer";
    static final String ACTION_REST_DONE = "com.moyuan.fitness.action.REST_TIMER_DONE";

    private RestTimerAlarm() {}

    static void createChannel(Context context) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.O) return;
        NotificationManager nm = context.getSystemService(NotificationManager.class);
        if (nm == null || nm.getNotificationChannel(CHANNEL_ID) != null) return;
        NotificationChannel channel = new NotificationChannel(
                CHANNEL_ID,
                "组间休息提醒",
                NotificationManager.IMPORTANCE_HIGH
        );
        channel.setDescription("组间休息结束后提醒开始下一组");
        channel.enableVibration(true);
        channel.setVibrationPattern(new long[]{0, 300, 150, 300});
        channel.enableLights(true);
        channel.setLightColor(Color.rgb(255, 90, 31));
        channel.setLockscreenVisibility(android.app.Notification.VISIBILITY_PUBLIC);
        nm.createNotificationChannel(channel);
    }

    static PendingIntent alarmIntent(Context context) {
        Intent intent = new Intent(context, RestTimerReceiver.class);
        intent.setAction(ACTION_REST_DONE);
        int flags = PendingIntent.FLAG_UPDATE_CURRENT;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) flags |= PendingIntent.FLAG_IMMUTABLE;
        return PendingIntent.getBroadcast(context, ALARM_REQUEST_CODE, intent, flags);
    }

    static void schedule(Context context, long endAtMillis, int totalSeconds) {
        Context app = context.getApplicationContext();
        createChannel(app);
        if (endAtMillis <= System.currentTimeMillis()) return;
        AlarmManager am = (AlarmManager) app.getSystemService(Context.ALARM_SERVICE);
        if (am == null) return;

        PendingIntent pi = alarmIntent(app);
        am.cancel(pi);
        NotificationManager nm = (NotificationManager) app.getSystemService(Context.NOTIFICATION_SERVICE);
        if (nm != null) nm.cancel(NOTIFICATION_ID);

        long triggerAt = Math.max(endAtMillis, System.currentTimeMillis() + 300);
        boolean exactAllowed = true;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            exactAllowed = am.canScheduleExactAlarms();
        }
        if (exactAllowed) {
            am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, triggerAt, pi);
        } else {
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, triggerAt, pi);
        }
    }

    static void cancel(Context context) {
        Context app = context.getApplicationContext();
        AlarmManager am = (AlarmManager) app.getSystemService(Context.ALARM_SERVICE);
        if (am != null) am.cancel(alarmIntent(app));
        NotificationManager nm = (NotificationManager) app.getSystemService(Context.NOTIFICATION_SERVICE);
        if (nm != null) nm.cancel(NOTIFICATION_ID);
    }
}

package com.moyuan.fitness;

import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.util.Log;

import androidx.core.app.NotificationCompat;
import androidx.core.app.NotificationManagerCompat;

/** Posts the "rest finished" notification when the wake-up alarm fires. */
public class RestTimerReceiver extends BroadcastReceiver {

    private static final String TAG = "KeliRestTimer";

    @Override
    public void onReceive(Context context, Intent intent) {
        if (intent == null || !RestTimerAlarm.ACTION_REST_DONE.equals(intent.getAction())) return;
        RestTimerAlarm.createChannel(context);

        Intent launch = context.getPackageManager().getLaunchIntentForPackage(context.getPackageName());
        PendingIntent contentIntent = null;
        if (launch != null) {
            launch.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP);
            contentIntent = PendingIntent.getActivity(
                    context,
                    0,
                    launch,
                    PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE
            );
        }

        NotificationCompat.Builder builder = new NotificationCompat.Builder(context, RestTimerAlarm.CHANNEL_ID)
                .setSmallIcon(R.drawable.ic_notification)
                .setContentTitle("休息结束")
                .setContentText("可以开始下一组")
                .setPriority(NotificationCompat.PRIORITY_HIGH)
                .setCategory(NotificationCompat.CATEGORY_ALARM)
                .setVisibility(NotificationCompat.VISIBILITY_PUBLIC)
                .setAutoCancel(true)
                .setDefaults(NotificationCompat.DEFAULT_ALL)
                .setVibrate(new long[]{0, 300, 150, 300});
        if (contentIntent != null) builder.setContentIntent(contentIntent);

        try {
            NotificationManagerCompat.from(context).notify(RestTimerAlarm.NOTIFICATION_ID, builder.build());
        } catch (SecurityException e) {
            Log.w(TAG, "Notification permission not granted", e);
        }
    }
}

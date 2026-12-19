package app.chronos.personal;

import android.Manifest;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.os.Build;
import androidx.core.app.NotificationCompat;
import com.getcapacitor.JSObject;
import com.getcapacitor.PermissionState;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.annotation.Permission;
import com.getcapacitor.annotation.PermissionCallback;

@CapacitorPlugin(name = "TimerNotification", permissions = {
    @Permission(alias = "notifications", strings = { Manifest.permission.POST_NOTIFICATIONS })
})
public class TimerNotificationPlugin extends Plugin {
    private static final String CHANNEL = "chronos_timer";
    private static final int ID = 4104;

    @PluginMethod
    public void sync(PluginCall call) {
        if (Build.VERSION.SDK_INT >= 33 &&
            getPermissionState("notifications") != PermissionState.GRANTED) {
            if (Boolean.TRUE.equals(call.getBoolean("allowPrompt", false))) {
                requestPermissionForAlias("notifications", call, "permissionResult");
            } else {
                call.resolve();
            }
            return;
        }
        publish(call);
    }

    @PermissionCallback
    private void permissionResult(PluginCall call) {
        if (getPermissionState("notifications") == PermissionState.GRANTED) {
            publish(call);
        } else {
            call.reject("Уведомления не разрешены");
        }
    }

    private void publish(PluginCall call) {
        Context context = getContext();
        NotificationManager manager = (NotificationManager) context.getSystemService(Context.NOTIFICATION_SERVICE);
        if (manager == null) {
            call.reject("Уведомления недоступны");
            return;
        }
        if (Build.VERSION.SDK_INT >= 26) {
            manager.createNotificationChannel(new NotificationChannel(
                CHANNEL, "Секундомер", NotificationManager.IMPORTANCE_LOW));
        }
        Intent intent = new Intent(context, MainActivity.class);
        intent.setFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP | Intent.FLAG_ACTIVITY_CLEAR_TOP);
        PendingIntent open = PendingIntent.getActivity(context, 0, intent,
            PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        long elapsed = Math.max(0L, call.getData().optLong("elapsed", 0L));
        boolean running = Boolean.TRUE.equals(call.getBoolean("running", false));
        NotificationCompat.Builder notification = new NotificationCompat.Builder(context, CHANNEL)
            .setSmallIcon(R.drawable.chronos_notification)
            .setContentTitle(call.getString("name", "Деятельность"))
            .setContentIntent(open)
            .setOnlyAlertOnce(true)
            .setOngoing(true)
            .setAutoCancel(false)
            .setShowWhen(running);
        if (running) {
            notification.setWhen(System.currentTimeMillis() - elapsed)
                .setUsesChronometer(true)
                .setContentText("Секундомер работает");
        } else {
            long seconds = elapsed / 1000;
            String time = String.format(java.util.Locale.US, "%02d:%02d:%02d",
                seconds / 3600, (seconds / 60) % 60, seconds % 60);
            notification.setContentText("Пауза · " + time);
        }
        try {
            manager.notify(ID, notification.build());
            call.resolve(new JSObject());
        } catch (SecurityException exception) {
            call.reject("Уведомления не разрешены");
        }
    }

    @PluginMethod
    public void clear(PluginCall call) {
        NotificationManager manager = (NotificationManager) getContext()
            .getSystemService(Context.NOTIFICATION_SERVICE);
        if (manager != null) manager.cancel(ID);
        call.resolve();
    }
}

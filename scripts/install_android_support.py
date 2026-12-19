"""Install CHRONOS native components into the generated Capacitor project."""
from pathlib import Path
import re
import shutil

root = Path(__file__).resolve().parents[1]
app = root / "android/app/src/main"
java = app / "java/app/chronos/personal"
java.mkdir(parents=True, exist_ok=True)
shutil.copyfile(root / "android-support/TimerNotificationPlugin.java",
                java / "TimerNotificationPlugin.java")
(java / "MainActivity.java").write_text("""package app.chronos.personal;

import android.os.Bundle;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(TimerNotificationPlugin.class);
        super.onCreate(savedInstanceState);
    }
}
""", encoding="utf-8")

drawable = app / "res/drawable"
drawable.mkdir(parents=True, exist_ok=True)
for name in ("chronos_notification.xml", "chronos_icon.xml"):
    shutil.copyfile(root / "android-support" / name, drawable / name)

manifest = app / "AndroidManifest.xml"
content = manifest.read_text(encoding="utf-8")
if "android.permission.POST_NOTIFICATIONS" not in content:
    content = content.replace("<application",
        '<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />\n    <application', 1)
for attribute in ("icon", "roundIcon"):
    content = re.sub(r'android:' + attribute + r'="[^"]+"',
                     'android:' + attribute + '="@drawable/chronos_icon"', content)
manifest.write_text(content, encoding="utf-8")

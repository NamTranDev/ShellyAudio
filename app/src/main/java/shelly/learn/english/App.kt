package shelly.learn.english

import android.app.AlarmManager
import android.app.Application
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.util.Log
import kotlin.system.exitProcess

class App : Application() {

    companion object {
        private const val PREF_NAME = "crash_prefs"
        private const val KEY_LAST_ERROR = "last_error"
        private const val KEY_ERROR_COUNT = "error_count"
        private const val MAX_RETRY = 5
    }

    override fun onCreate() {
        super.onCreate()

//        Thread.setDefaultUncaughtExceptionHandler { _, throwable ->
//            val prefs = getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE)
//            val lastError = prefs.getString(KEY_LAST_ERROR, "")
//            val currentError = throwable::class.java.name
//            var count = prefs.getInt(KEY_ERROR_COUNT, 0)
//
//            if (currentError == lastError) {
//                count += 1
//            } else {
//                count = 1
//            }
//
//            prefs.edit()
//                .putString(KEY_LAST_ERROR, currentError)
//                .putInt(KEY_ERROR_COUNT, count)
//                .apply()
//
//            if (count >= MAX_RETRY) {
//                // ⚠️ Dừng restart và gửi cảnh báo (giả lập bằng log)
//                Log.e("CRASH", "Too many crashes of same type: $currentError ($count times)")
//
//                // TODO: Gửi email hoặc gọi API ở đây nếu bạn muốn
//
//                // Exit mà không restart
//                exitProcess(1)
//            } else {
//                // 🌀 Restart app như bình thường
//                val intent = Intent(applicationContext, MainActivity::class.java).apply {
//                    addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
//                }
//
//                val pendingIntent = PendingIntent.getActivity(
//                    applicationContext, 0, intent,
//                    PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_CANCEL_CURRENT
//                )
//
//                val mgr = getSystemService(Context.ALARM_SERVICE) as AlarmManager
//                mgr.set(AlarmManager.RTC, System.currentTimeMillis() + 1000, pendingIntent)
//
//                exitProcess(2)
//            }
//        }
    }
}
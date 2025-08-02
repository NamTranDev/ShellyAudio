package shelly.learn.english

import android.app.*
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.media.MediaPlayer
import android.os.Build
import android.os.IBinder
import androidx.core.app.NotificationCompat
import java.io.IOException
import java.util.*

class AudioService : Service() {

    companion object {
        private const val NOTIFICATION_ID = 1
        private const val CHANNEL_ID = "audio_service_channel"
        var mediaPlayer: MediaPlayer? = null
        var currentFileName: String = ""
    }

    private lateinit var fileList: List<String>
    private var currentIndex = 0

    override fun onCreate() {
        super.onCreate()
        createNotificationChannel()
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        if (!isWithinAllowedTime()) {
            return START_NOT_STICKY
        }

        if (intent?.getStringExtra("ARGUMENT") == "Init"){
            fileList = getAssetFileList(this)
            if (fileList.isEmpty()) {
                stopSelf()
                return START_NOT_STICKY
            }

            fileList = fileList.shuffled()
            currentIndex = 0
            startPlayingCurrentFile()
        }else{
            mediaPlayer?.run {
                if (!isPlaying)
                    start()
            }
        }

        return START_STICKY
    }

    private fun startPlayingCurrentFile() {
        if (currentIndex >= fileList.size) {
            currentIndex = 0
            fileList.shuffled()
            startPlayingCurrentFile()
            return
        }

        val currentFile = fileList[currentIndex]
        currentFileName = currentFile

        val notification = buildNotification(currentFile)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
            startForeground(NOTIFICATION_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_MEDIA_PLAYBACK)
        } else {
            startForeground(NOTIFICATION_ID, notification)
        }

        try {
            val afd = assets.openFd(currentFile)
            mediaPlayer = MediaPlayer()
            mediaPlayer?.setDataSource(afd.fileDescriptor, afd.startOffset, afd.length)
            mediaPlayer?.prepare()
            mediaPlayer?.setOnCompletionListener {
                currentIndex++
                startPlayingCurrentFile()
            }
            mediaPlayer?.start()
        } catch (e: IOException) {
            e.printStackTrace()
            stopSelf()
        }
    }

    override fun onDestroy() {
        mediaPlayer?.stop()
        mediaPlayer?.release()
        mediaPlayer = null
        super.onDestroy()
    }

    override fun onBind(intent: Intent?): IBinder? = null

    private fun buildNotification(fileName: String): Notification {
        val pendingIntent = PendingIntent.getActivity(
            this,
            0,
            Intent(this, MainActivity::class.java),
            PendingIntent.FLAG_IMMUTABLE
        )

        return NotificationCompat.Builder(this, CHANNEL_ID)
            .setContentTitle("Đang phát file: ${fileName.substringAfterLast("/")}")
            .setContentText("Trong giờ cho phép")
            .setContentIntent(pendingIntent)
            .build()
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                CHANNEL_ID,
                "Kênh phát nhạc",
                NotificationManager.IMPORTANCE_LOW
            )
            val manager = getSystemService(NotificationManager::class.java)
            manager?.createNotificationChannel(channel)
        }
    }

    private fun getAssetFileList(context: Context): List<String> {
        val assetManager = context.assets
        val folders = listOf("song_short", "story_short")
        val fileList = mutableListOf<String>()

        for (folder in folders) {
            try {
                val files = assetManager.list(folder)
                files?.forEach { file ->
                    fileList.add("$folder/$file") // Lưu đường dẫn đầy đủ để mở
                }
            } catch (e: IOException) {
                e.printStackTrace()
            }
        }

        return fileList
    }
}
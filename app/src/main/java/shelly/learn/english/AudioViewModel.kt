package shelly.learn.english

import android.content.Context
import androidx.compose.runtime.State
import androidx.compose.runtime.mutableStateOf
import androidx.lifecycle.ViewModel
import java.util.Timer
import java.util.TimerTask
import kotlin.concurrent.timer

class AudioViewModel(context: Context) : ViewModel() {

    private val _audioState = mutableStateOf(AudioState())
    val audioState: State<AudioState> = _audioState

    private var timer: Timer? = null

    init {
        timer = timer(period = 1000) {
            val player = AudioService.mediaPlayer ?: return@timer
            _audioState.value = AudioState(
                fileName = AudioService.currentFileName,
                duration = player.duration,
                currentPosition = player.currentPosition
            )
        }
    }

    override fun onCleared() {
        super.onCleared()
        timer?.cancel()
    }
}
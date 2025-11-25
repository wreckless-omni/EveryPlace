import sounddevice as sd
import wavio as wv
from datetime import datetime



class Recording_Methods:
    def recording (self):

        now = datetime.now()
        current_date = now.strftime("%Y-%m-%d_%H-%M-%S") + ".wav"

        # Sampling frequency
        freq = 44100

        # Recording duration
        duration = 5

        # Start recorder with the given values of
        # duration and sample frequency
        recording = sd.rec(int(duration * freq),
                           samplerate=freq, channels=2)

        # Record audio for the given number of seconds
        sd.wait()

        # Convert the NumPy array to audio file
        wv.write(current_date , recording, freq, sampwidth=2)

# SEAM - Microphone

import sounddevice as sd
import soundfile as sf
import numpy as np
from collections import deque


class Microphone:

    def __init__(self, sample_rate=16000):
        self.sample_rate = sample_rate

    # Original fixed-duration recording (kept for testing)
    def record(self, duration=5, filename="voice/input.wav"):

        print("SEAM: Listening...")

        recording = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32"
        )

        sd.wait()

        sf.write(filename, recording, self.sample_rate)

        print("SEAM: Recording complete.")

        return filename

    # New speech-detection recording
    def record_until_silence(
        self,
        filename="voice/input.wav",
        threshold=0.015,
        silence_duration=1.2,
        max_duration=15,
        start_timeout=10
    ):

        block_duration = 0.03
        block_size = int(self.sample_rate * block_duration)

        silence_blocks = int(silence_duration / block_duration)
        max_blocks = int(max_duration / block_duration)
        timeout_blocks = int(start_timeout / block_duration)

        pre_roll = deque(maxlen=5)
        frames = []

        started = False
        silent_count = 0
        waiting_count = 0

        print("SEAM: Listening...")

        with sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="float32",
            blocksize=block_size
        ) as stream:

            while len(frames) < max_blocks:

                audio, overflowed = stream.read(block_size)

                volume = np.sqrt(np.mean(audio ** 2))

                if not started:

                    pre_roll.append(audio.copy())
                    waiting_count += 1

                    if volume > threshold:
                        started = True
                        frames.extend(pre_roll)
                        print("SEAM: Speech detected!")

                    elif waiting_count >= timeout_blocks:
                        print("SEAM: No speech detected.")
                        return None

                else:

                    frames.append(audio.copy())

                    if volume < threshold:
                        silent_count += 1
                    else:
                        silent_count = 0

                    if silent_count >= silence_blocks:
                        break

        recording = np.concatenate(frames, axis=0)

        sf.write(filename, recording, self.sample_rate)

        print("SEAM: Recording complete.")

        return filename

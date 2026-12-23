
# SEAM - Wake Word Detection

import numpy as np
import sounddevice as sd
from pathlib import Path
from openwakeword.model import Model


class WakeWordDetector:

    def __init__(self):

        self.model_path = (
            Path(__file__).parent / "models" / "hey_seam.onnx"
        )

        self.sample_rate = 16000
        self.chunk_size = 1280
        self.threshold = 0.5

        print("SEAM: Loading wake-word model...")

        self.model = Model(
            wakeword_models=[str(self.model_path)],
            inference_framework="onnx"
        )

        print("SEAM: Wake-word detector ready!")

    def wait_for_wake_word(self):

        print("\nSEAM: Waiting for 'Hey SEAM'...")

        with sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="int16",
            blocksize=self.chunk_size
        ) as stream:

            while True:

                audio, overflowed = stream.read(self.chunk_size)

                audio = np.asarray(audio).reshape(-1)

                prediction = self.model.predict(audio)

                score = float(prediction["hey_seam"])

                if score >= self.threshold:

                    print("\nSEAM: Hey SEAM detected!")

                    self.model.reset()

                    return True

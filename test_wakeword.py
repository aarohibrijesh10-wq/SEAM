

import numpy as np
import sounddevice as sd

from pathlib import Path
from openwakeword.model import Model

MODEL_PATH = Path("voice/models/hey_seam.onnx")

print("SEAM: Loading wake-word detector...")

wake_model = Model(
    wakeword_models=[str(MODEL_PATH)],
    inference_framework="onnx"
)

SAMPLE_RATE = 16000
CHUNK_SIZE = 1280
THRESHOLD = 0.5

print("SEAM: Microphone ready!")
print("Say 'Hey SEAM' to activate.")
print("Press Ctrl+C to stop.\n")

try:
    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
        blocksize=CHUNK_SIZE
    ) as stream:

        while True:
            audio, overflowed = stream.read(CHUNK_SIZE)

            audio = np.asarray(audio).reshape(-1)

            prediction = wake_model.predict(audio)

            score = prediction["hey_seam"]

            print(
                f"\rWake-word confidence: {score:.3f}",
                end="",
                flush=True
            )

            if score >= THRESHOLD:
                print("\n\nSEAM: Hey SEAM detected!")
                wake_model.reset()

except KeyboardInterrupt:
    print("\nSEAM: Wake-word test stopped.")

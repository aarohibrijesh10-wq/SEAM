
from voice.microphone import Microphone

mic = Microphone()

audio_file = mic.record(duration=5)

print("Audio saved at:", audio_file)

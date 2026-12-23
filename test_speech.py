
# SEAM - Speech Recognition Test

from voice.speech_recognition import SpeechRecognition

recognizer = SpeechRecognition()

print("SEAM: Processing your recording...")

text = recognizer.listen("voice/input.wav")

print("\nRecognised speech:")
print(text)

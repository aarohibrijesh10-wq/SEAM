
import asyncio
from voice.text_to_speech import TextToSpeech

tts = TextToSpeech()

text = "Hello! I am SEAM, your personal AI assistant. How can I help you today?"

audio_file = asyncio.run(
    tts.generate_audio(text)
)

print("SEAM: Speaking...")

tts.speak(audio_file)

print("SEAM: Finished speaking!")


# SEAM - Text to Speech

import asyncio
import edge_tts
import pygame


class TextToSpeech:

    def __init__(self, voice="en-US-AndrewNeural"):
        self.voice = voice

    async def generate_audio(
        self,
        text,
        filename="voice/response.mp3"
    ):

        communicate = edge_tts.Communicate(
            text,
            self.voice
        )

        await communicate.save(filename)

        return filename

    def speak(self, filename="voice/response.mp3"):

        pygame.mixer.init()
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        clock = pygame.time.Clock()

        while pygame.mixer.music.get_busy():
            clock.tick(10)

        pygame.mixer.quit()

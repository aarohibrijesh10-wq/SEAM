
# SEAM - Voice Assistant

import asyncio
import re

from edge_tts import text

from voice.microphone import Microphone
from voice.speech_recognition import SpeechRecognition
from voice.text_to_speech import TextToSpeech
from voice.wake_word import WakeWordDetector

from core.conversation import ConversationManager


class VoiceAssistant:

    def __init__(self):

        self.wake_word = WakeWordDetector()

        self.microphone = Microphone()
        self.recognizer = SpeechRecognition()
        self.conversation = ConversationManager()
        self.tts = TextToSpeech()

        self.exit_commands = [
            "exit",
            "quit",
            "goodbye",
            "good bye",
            "bye",
            "stop"
        ]

        print("SEAM: Voice assistant initialized!")

    def clean_for_speech(self, text):

        # Remove emojis and non-verbal symbols
        text = re.sub(
            r'[^\w\s.,!?;:\'\"()-]',
            '',
            text
        )

        return text.strip()

    def speak_response(self, response):

        print(f"\nSEAM: {response}")

        spoken_response = self.clean_for_speech(response)

        if not spoken_response:
            return

        audio_file = asyncio.run(
            self.tts.generate_audio(spoken_response)
        )

        self.tts.speak(audio_file)

    def conversation_loop(self):

        print("\nSEAM: Conversation started!")

        while True:

            # Record the user's command
            audio_file = self.microphone.record_until_silence()

            if audio_file is None:
                continue

            # Convert speech to text
            recognized_text = self.recognizer.listen(audio_file)

            if not recognized_text:
                print("SEAM: I couldn't understand that.")
                continue

            print(f"\nYou: {recognized_text}")

            # Normalize command
            command = re.sub(
                r"[^\w\s]",
                "",
                recognized_text.lower()
            ).strip()

            # Check exit commands
            if command in self.exit_commands:

                print("\nSEAM: Conversation ended.")
                break

            # Generate AI response
            response = self.conversation.send_message(
                recognized_text
            )

            # Speak AI response
            self.speak_response(response)

    def listen_and_respond(self):

        print("\nSEAM: Voice assistant is running!")

        while True:

            # Wait for wake word
            detected = self.wake_word.wait_for_wake_word()

            if detected:

                # Start conversation automatically
                self.conversation_loop()

                print("\nSEAM: Returning to wake-word mode...")



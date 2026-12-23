
# SEAM - Speech Recognition

from faster_whisper import WhisperModel


class SpeechRecognition:

    def __init__(self):
        self.model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

    def listen(self, audio_file):

        segments, info = self.model.transcribe(
            audio_file,
            beam_size=5
        )

        text = " ".join(
            segment.text for segment in segments
        )

        return text.strip()

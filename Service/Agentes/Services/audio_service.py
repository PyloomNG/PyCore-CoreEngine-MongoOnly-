from .whisper_service import WhisperService
from .tts_service import TTSService
import numpy as np

class AudioService:
    def __init__(self):
        self.whisper = WhisperService()
        self.tts = TTSService(engine='coqui')  # o 'bark'

    def speech_to_text(self, audio_data: np.ndarray) -> str:
        text = self.whisper.transcribe_audio(audio_data)
        print(f"[DEBUG] Texto transcrito: '{text}'")
        return text

    def text_to_speech(self, text: str) -> str:
        return self.tts.text_to_speech(text)
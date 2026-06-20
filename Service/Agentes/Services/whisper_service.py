from pywhispercpp.model import Model
import tempfile
import os
import numpy as np
from scipy.io.wavfile import write  # Add this import

class WhisperService:
    def __init__(self, model_size='small', language='es'):
        self.model = Model(model=model_size, n_threads=4)
        self.language = language

    def transcribe_audio(self, audio_data: np.ndarray, sample_rate: int = 16000) -> str:
        """Transcribe audio data to text"""
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            write(f.name, sample_rate, audio_data)  # Now this is properly defined
            segments = self.model.transcribe(f.name, language=self.language)
            os.remove(f.name)
            return " ".join([seg.text for seg in segments]).strip()
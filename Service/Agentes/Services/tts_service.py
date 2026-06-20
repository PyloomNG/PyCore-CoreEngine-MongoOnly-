import tempfile
import base64
import os
from TTS.api import TTS  # Para Coqui TTS
# from bark import generate_audio, preload_models  # Para Bark (opcional)

class TTSService:
    def __init__(self, engine='coqui', voice_id=None):
        self.engine = engine
        self.voice_id = voice_id or 'es'
        
        if engine == 'coqui':
            # Modelo en español recomendado para Coqui
            self.model = TTS(model_name="tts_models/multilingual/multi-dataset/your_tts", progress_bar=False)
        elif engine == 'bark':
            # preload_models()  # Para Bark
            pass

    def text_to_speech(self, text: str) -> str:
        """Convert text to base64 encoded audio"""
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            if self.engine == 'coqui':
                self.model.tts_to_file(text=text, speaker_wav="path_to_speaker_audio.wav", language="es", file_path=f.name)
            elif self.engine == 'bark':
                # audio_array = generate_audio(text, history_prompt=self.voice_id)
                # write(f.name, SAMPLE_RATE, audio_array)
                pass
            
            # Leer y codificar el audio
            with open(f.name, 'rb') as audio_file:
                audio_base64 = base64.b64encode(audio_file.read()).decode('utf-8')
            
            os.remove(f.name)
            return audio_base64
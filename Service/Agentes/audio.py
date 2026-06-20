from pywhispercpp.model import Model, constants  # La clase correcta es Model, no WhisperCPP
import sounddevice as sd
from scipy.io.wavfile import write
import tempfile
import os
constants.MODELS_DIR = "whisper.cpp/models"  # Define tu propia carpeta de modelos


# Configuración de la grabación
DURACION = 5  # segundos
FRECUENCIA_MUESTREO = 16000  # Hz (16kHz es el estándar para Whisper)
CANALES = 1  # Mono

print("🎙️ Grabando...")
audio = sd.rec(
    int(DURACION * FRECUENCIA_MUESTREO),
    samplerate=FRECUENCIA_MUESTREO,
    channels=CANALES,
    dtype='int16'
)
sd.wait()  # Espera hasta que termine la grabación
print("✅ Grabación finalizada.")

# Guardar en un archivo temporal .wav
with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
    write(f.name, FRECUENCIA_MUESTREO, audio)
    temp_filename = f.name

modelo = Model(model='small', n_threads=8)
# Transcribir el audio
segmentos = modelo.transcribe(temp_filename, language='es')  # ✅ Forzar español

print("📝 Transcripción:")
for segmento in segmentos:
    print(segmento.text)  # Imprime cada segmento de texto

# Eliminar el archivo temporal
os.remove(temp_filename)
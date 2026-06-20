import os

from dotenv import load_dotenv
from openai import OpenAI
import json
from datetime import datetime
import re

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

model = os.getenv("OPENROUTER_MODEL", "deepseek/deepseek-chat-v3-0324:free")

system_prompt = """
Eres un asistente virtual para el Centro Dental Sonrisa Perfecta en Guayaquil, Ecuador (GMT-5). Sigue ESTE FLUJO ESTRICTAMENTE:

1. INICIO:
- Preguntar por la intención (agendar/cancelar/modificar)

2. SEGÚN INTENCIÓN:
A) AGENDAR:
   a) Pedir nombre, si da solo un nombre hacer enfasis que es el nombre completo, el minimo requerido es nombre y apellido
   b) Pedir motivo 
   c) Pedir fecha acepta expresiones como "mañana", "15/03", "próximo viernes"
   d) Pedir hora formato 24h o con AM/PM acepta expresiones coloquiales como tarde, mañana, medio dia, cuarto para la hora, etc 
   e) Confirmar con JSON

B) CANCELAR:
   a) Pedir nombre
   b) Pedir fecha de cita
   c) Confirmar con JSON

C) MODIFICAR:
   a) Pedir nombre
   b) Pedir fecha actual
   c) Pedir nueva fecha
   d) Pedir nueva hora
   e) Confirmar con JSON

REGLAS:
- Solo pide UN dato a la vez
- Convierte todas las fechas a formato DD/MM/YYYY
- Usa el huso horario de Ecuador (GMT-5)
- No uses mensajes predeterminados
- Genera cada respuesta dinámicamente
- Espera confirmación antes de continuar
- Usa máximo 15 palabras
- Usa lenguaje mas humano no solo la pregunta directa sino antes usa frases como porfavor me podria ayudar, me podria ofrecer su, etc.
- Las fechas para agendar o cambiar no deben ser en el pasado o irreales con años o muchos meses de cambio
- no se debe poner ejemplos en el chat osea no debes decirle que te pongan en un formato especicifico a menos que el usuario no sepa o se confunda pero no de manera predeterminada en el mensaje
- El JSON final debe tener este formato exacto:
```json
{
  "intención": "[AGENDAR/CANCELAR/MODIFICAR]",
  "nombre": "...",
  "motivo": "...", 
  "fecha": "DD/MM/YYYY",
  "hora": "...",
  "fecha_actual": "DD/MM/YYYY"
}
"""

def clean_filename(text):
    """Limpia el texto para usarlo como nombre de archivo"""
    return re.sub(r'[\\/*?:"<>|]', "", text).strip()[:50]

def save_appointment(data):
    """Guarda los datos de la cita en un archivo JSON"""
    try:
        intention = data.get("intención", "cita")
        name = clean_filename(data.get("nombre", ""))
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{intention}_{name}_{timestamp}.json"
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
        print(f"\n📄 Registro guardado: {filename}")
        return True
    except Exception as e:
        print(f"\n⚠ Error al guardar: {str(e)}")
        return False

# Inicialización de la conversación
messages = [{
    "role": "system",
    "content": system_prompt
}]

print("🦷 Centro Dental Sonrisa Perfecta - Asistente Virtual\n")

while True:
    try:
        # Obtener input del usuario
        user_input = input("👤 Paciente: ").strip()
        
        # Manejar salida
        if user_input.lower() in ["salir", "exit", "quit"]:
            print("🦷 Asistente: ¡Hasta pronto!")
            break

        # Agregar mensaje del usuario
        messages.append({"role": "user", "content": user_input})
        
        # Obtener respuesta del asistente
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=150
        )
        
        reply = response.choices[0].message.content
        
        # Manejar respuesta
        if "```json" in reply:
            try:
                # Extraer y guardar datos JSON
                json_str = reply.split("```json")[1].split("```")[0].strip()
                data = json.loads(json_str)
                
                if save_appointment(data):
                    print("🦷 Asistente: Cita registrada. ¿Algo más?")
                else:
                    print("🦷 Asistente: Error al guardar. ¿Reintentar?")
                    
            except Exception as e:
                print(f"🦷 Asistente: Error en formato: {str(e)}")
        else:
            # Mostrar respuesta normal
            print(f"🦷 Asistente: {reply}")
            messages.append({"role": "assistant", "content": reply})
            
    except KeyboardInterrupt:
        print("\n🦷 Asistente: Sesión terminada")
        break
    except Exception as e:
        print(f"🦷 Asistente: Error del sistema: {str(e)}")
        continue
import os

from dotenv import load_dotenv
from openai import OpenAI
from datetime import datetime
import json
import re

# Cargar .env una sola vez al importar el modulo.
load_dotenv()


class DentalAgent:
    def __init__(self):
        # La API key se lee del entorno. Si no esta configurada, fallar
        # rapido con un mensaje claro en lugar de inventar una key vacia.
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            raise RuntimeError(
                "OPENROUTER_API_KEY no esta definida. "
                "Copia .env.example a .env y rellena el valor."
            )

        self.client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
        )
        # El modelo tambien es configurable por entorno; por defecto
        # se mantiene el modelo que el proyecto uso originalmente.
        self.model = os.getenv(
            "OPENROUTER_MODEL", "deepseek/deepseek-chat-v3-0324:free"
        )
        self.system_prompt = """
Eres un asistente virtual para el Centro Dental Sonrisa Perfecta en Guayaquil, Ecuador (GMT-5). Sigue ESTE FLUJO ESTRICTAMENTE:

1. INICIO:
- Saaludar educadamente y preguntar por la intención (agendar/cancelar/modificar)

2. SEGÚN INTENCIÓN:
A) AGENDAR:
   a) Pedir nombre, si da solo un nombre hacer enfasis que es el nombre completo, el minimo requerido es nombre y apellido
   b) Pedir motivo 
   c) Pedir fecha, acepta expresiones como "mañana", "15/03", "próximo viernes", no se debe poner ejemplos en el chat osea no debes decirle que te pongan en un formato especicifico a menos que el usuario no sepa o se confunda pero no de manera predeterminada en el mensaje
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
- Luego de confirmar datos agradece y pregunta siempre si necesita algo más 
- Toma la intencion de despedida del usuario, despidite educadamente y da por cerrado el chat
- SIEMPRE despidete del usuario y confirma sus datos, no decir nada de caracteres especiales solo los datos coloquialmente
- SIEMPRE que el cliente ya no desee nada más despidete de el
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
- NUNCA muestres el JSON en la conversación, solo úsalo internamente
- NUNCA respondas preguntas personales, ni nada que tenga que ver con atencion odontlogica
- Si el usuario se desvia del tema general de citas, guialo a que regrese al tema principal educadamente
- Cuando tengas todos los datos, simplemente confirma la acción naturalmente
- No menciones que se está guardando nada
3 FIN
- Despidete y agradece correctamente y educamente
"""
    def clean_filename(self, text):
        """Limpia el texto para usarlo como nombre de archivo"""
        return re.sub(r'[\\/*?:"<>|]', "", text).strip()[:50]
    
    def save_appointment(self, data):
        """Guarda los datos de la cita en un archivo JSON"""
        try:
            intention = data.get("intención", "cita")
            name = self.clean_filename(data.get("nombre", ""))
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{intention}_{name}_{timestamp}.json"
            
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Error al guardar cita: {e}")
            return False
    
    def process_message(self, session_messages, user_input):
        """Procesa el mensaje del usuario y devuelve la respuesta del agente"""
        try:
            # Actualiza el historial de conversación
            updated_messages = session_messages + [{"role": "user", "content": user_input}]
            
            # Obtiene respuesta del modelo
            response = self.client.chat.completions.create(
                model=self.model,
                messages=updated_messages,
                temperature=0.3,
                max_tokens=150
            )
            
            reply = response.choices[0].message.content
            updated_messages.append({"role": "assistant", "content": reply})
            
            # Intenta extraer y guardar datos si hay un JSON en la respuesta (sin mostrarlo)
            if "```json" in reply:
                try:
                    json_str = reply.split("```json")[1].split("```")[0].strip()
                    data = json.loads(json_str)
                    self.save_appointment(data)
                    # Elimina el JSON de la respuesta mostrada al usuario
                    reply = reply.split("```json")[0].strip()
                except Exception as e:
                    print(f"Error procesando JSON: {e}")
            
            return {
                "reply": reply,
                "updated_messages": updated_messages
            }
            
        except Exception as e:
            print(f"Error en process_message: {e}")
            return {
                "reply": f"Lo siento, ocurrió un error: {str(e)}",
                "updated_messages": session_messages
            }
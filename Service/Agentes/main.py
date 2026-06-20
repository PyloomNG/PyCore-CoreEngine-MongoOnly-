# -*- coding: utf-8 -*-
import warnings
from datetime import datetime
import json
import re
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Configuración general
warnings.simplefilter("ignore")
MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
CITAS_FILE = "citas.json"
CONVERSACION_FILE = "conversacion.txt"  # Nuevo archivo para guardar la conversación

# Cargar modelo en CPU
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    device_map="cpu",
    torch_dtype=torch.float32
)
model.eval()


class AsistenteCitas:
    def __init__(self):
        self.datos = {}
        self.historial = []

    def generar_respuesta(self, entrada_usuario):
        # Prompt limpio con formato especializado
        prompt = "<|system|>\nEres un asistente profesional para agendar citas médicas. Solo responde con lo necesario y directo. No muestres razonamientos ni explicaciones. Saluda, solicita datos y confirma brevemente.\n<|end|>\n"

        for user, asis in self.historial:
            prompt += f"<|user|>\n{user}\n<|end|>\n<|assistant|>\n{asis}\n<|end|>\n"

        prompt += f"<|user|>\n{entrada_usuario}\n<|end|>\n<|assistant|>"

        inputs = tokenizer(prompt, return_tensors="pt")
        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=150,
                pad_token_id=tokenizer.eos_token_id,
                do_sample=False
            )
        respuesta_completa = tokenizer.decode(outputs[0], skip_special_tokens=False)

        # Limpiar salida: solo lo generado después de "<|assistant|>"
        if "<|assistant|>" in respuesta_completa:
            respuesta_final = respuesta_completa.split("<|assistant|>")[-1].strip()
        else:
            respuesta_final = respuesta_completa.strip()

        # Eliminar tokens residuales
        for token in ["<|system|>", "<|user|>", "<|end|>", "</s>"]:
            respuesta_final = respuesta_final.split(token)[-1].strip()

        return respuesta_final

    def extraer_datos(self):
        prompt = "<|system|>\nExtrae los siguientes datos en formato JSON:\n{\n  \"nombre\": \"Nombre Apellido\",\n  \"fecha_hora\": \"DD/MM/AAAA HH:MM\",\n  \"motivo\": \"Texto breve (máx 10 palabras)\"\n}\n<|end|>\n"

        for user, asis in self.historial:
            prompt += f"<|user|>\n{user}\n<|end|>\n<|assistant|>\n{asis}\n<|end|>\n"

        prompt += "<|assistant|>"

        inputs = tokenizer(prompt, return_tensors="pt")
        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=500,
                pad_token_id=tokenizer.eos_token_id
            )
        respuesta = tokenizer.decode(outputs[0], skip_special_tokens=False)

        try:
            # Buscar contenido entre { } o [ ]
            match = re.search(r'\{.*\}|\[.*\]', respuesta, re.DOTALL)
            if match:
                json_str = match.group(0)
                data = json.loads(json_str)
                if self.validar_fecha(data.get("fecha_hora", "")):
                    return data
        except Exception as e:
            print(f"[Error al parsear JSON]: {e}")
        return {}

    def validar_fecha(self, fecha_str):
        try:
            datetime.strptime(fecha_str, "%d/%m/%Y %H:%M")
            return True
        except ValueError:
            return False

    def guardar_conversacion(self):
        """Guarda todo el historial de conversación en un archivo de texto"""
        try:
            with open(CONVERSACION_FILE, "w", encoding='utf-8') as f:
                f.write("Historial de Conversación - Asistente de Citas Médicas\n")
                f.write("="*60 + "\n\n")
                
                for user, asis in self.historial:
                    f.write(f"👤 Usuario: {user}\n")
                    f.write(f"🤖 Asistente: {asis}\n")
                    f.write("-"*50 + "\n")
                
                if self.datos:
                    f.write("\n📝 Datos extraídos de la cita:\n")
                    f.write(f"• Nombre: {self.datos.get('nombre', 'N/A')}\n")
                    f.write(f"• Fecha: {self.datos.get('fecha_hora', 'N/A')}\n")
                    f.write(f"• Motivo: {self.datos.get('motivo', 'N/A')}\n")
                
                f.write(f"\nGuardado el: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
        except Exception as e:
            print(f"[Error al guardar conversación]: {e}")

    # [Los demás métodos permanecen igual...]

    def iniciar_conversacion(self):
        print("📅 [Asistente listo]")
        saludo = self.generar_respuesta("Hola")
        print(f"🤖 {saludo}")

        while True:
            user_input = input("👤 ").strip()
            if user_input.lower() == "salir":
                print("🤖 Gracias por contactarnos. ¡Hasta pronto!")
                break

            respuesta = self.generar_respuesta(user_input)
            print(f"🤖 {respuesta}")
            self.historial.append((user_input, respuesta))

            if len(self.historial) > 4:
                self.datos = self.extraer_datos()
                if all(self.datos.values()):
                    break

        print("\n🤖 Confirmación de cita:")
        print(f"• Nombre: {self.datos['nombre']}")
        print(f"• Fecha: {self.datos['fecha_hora']}")
        print(f"• Motivo: {self.datos['motivo']}")
        
        # Guardar tanto la cita como la conversación
        self.guardar_cita(self.datos)
        self.guardar_conversacion()  # Nueva línea para guardar la conversación

    def guardar_cita(self, datos):
        try:
            with open(CITAS_FILE, "r+", encoding='utf-8') as f:
                try:
                    citas = json.load(f)
                except json.JSONDecodeError:
                    citas = []
                citas.append(datos)
                f.seek(0)
                json.dump(citas, f, indent=2, ensure_ascii=False)
        except FileNotFoundError:
            with open(CITAS_FILE, "w", encoding='utf-8') as f:
                json.dump([datos], f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    asistente = AsistenteCitas()
    asistente.iniciar_conversacion()
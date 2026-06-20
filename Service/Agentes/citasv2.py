import torch
from transformers import pipeline

# Cargar modelo
pipe = pipeline(
    "text-generation",
    model="./TinyLlama-1.1B-Chat-v1.0",
    torch_dtype=torch.bfloat16,
    device_map="auto"
)

# Historial inicial
mensajes = [
    {
        "role": "system",
        "content": (
            "Eres un asistente cordial y profesional para agendar citas médicas.\n"
            "Debes pedir exactamente 3 datos: nombre completo, fecha de la cita y motivo de la cita.\n"
            "No preguntes nada más. No repitas respuestas. Sé directo y educado."
            "Usa lenguaje mas humano no solo la pregunta directa sino antes usa frases como porfavor me podria ayudar, me podria ofrecer su, etc."
        )
    },
    {"role": "user", "content": "Hola, deseo reservar una cita."}
]

# Loop conversacional
while True:
    # Crear prompt con historial completo
    prompt = pipe.tokenizer.apply_chat_template(mensajes, tokenize=False, add_generation_prompt=True)

    # Generar respuesta (solo una)
    output = pipe(prompt, max_new_tokens=128, do_sample=False)[0]["generated_text"]
    respuesta = output.split("<|assistant|>")[-1].strip().split("<|user|>")[0].strip()

    # Mostrar
    print(f"\n🤖 Asistente: {respuesta}")

    # Entrada del usuario
    entrada = input("👤 Usted: ")
    if entrada.lower() in ["salir", "exit"]:
        break

    # Añadir interacción al historial
    mensajes.append({"role": "assistant", "content": respuesta})
    mensajes.append({"role": "user", "content": entrada})

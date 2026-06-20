import tensorflow_hub as hub
import tensorflow as tf
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
from datetime import datetime
import re

# === 1. Modelos ===
gpt_tokenizer = AutoTokenizer.from_pretrained("distilgpt2")
gpt_model = AutoModelForCausalLM.from_pretrained("distilgpt2").cpu()
qna_model = hub.load("https://tfhub.dev/see--/bert-base-uncased-tf2-qa/1")
bert_tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

# === 2. Sistema de Contexto Dinámico ===
def generar_contexto(user_input):
    prompt = (
        f"Conversación sobre cita médica. Usuario dice: '{user_input}'\n"
        f"Como asistente médico experto, genera una respuesta natural "
        f"que ayude a concretar la cita sin hacer preguntas genéricas. solo debes pedir nombre fecha\n"
        f"Contexto:"
    )
    
    inputs = gpt_tokenizer(prompt, return_tensors="pt").to("cpu")
    
    with torch.no_grad():
        outputs = gpt_model.generate(
            **inputs,
            max_new_tokens=150,
            temperature=0.8,
            repetition_penalty=1.2,
            do_sample=True
        )
    
    return gpt_tokenizer.decode(outputs[0], skip_special_tokens=True).split("Contexto:")[-1].strip()

# === 3. QnA Inteligente ===
def extraer_respuesta(consulta, contexto):
    # Filtrado de contexto
    contexto_limpio = re.sub(r'\s+', ' ', contexto).strip()
    
    # Encoding adaptativo
    encoding = bert_tokenizer(
        consulta,
        contexto_limpio,
        max_length=384,
        truncation='only_second',
        padding='max_length',
        return_tensors='tf'
    )
    
    # Predicción dinámica
    outputs = qna_model([encoding['input_ids'], 
                        encoding['attention_mask']])
    
    # Manejo de múltiples formatos de salida
    if hasattr(outputs, '__contains__') and 'start_logits' in outputs:
        start_logits = outputs['start_logits'][0].numpy()
        end_logits = outputs['end_logits'][0].numpy()
    else:
        start_logits = outputs[0][0].numpy()
        end_logits = outputs[1][0].numpy()
    
    # Extracción de span de respuesta
    answer_start = start_logits.argmax()
    answer_end = end_logits.argmax() + 1
    tokens = bert_tokenizer.convert_ids_to_tokens(encoding['input_ids'][0].numpy())
    respuesta = bert_tokenizer.convert_tokens_to_string(tokens[answer_start:answer_end])
    
    # Post-procesamiento inteligente
    respuesta = re.sub(r'\[(CLS|SEP|PAD)\]', '', respuesta).strip()
    if not respuesta or len(respuesta.split()) < 3:
        return "¿Podrías darme más detalles sobre tu necesidad médica?"
    
    return respuesta

# === 4. Sistema Conversacional ===
def chat():
    print("\n" + "═"*50)
    print(" 🏥 ASISTENTE DE CITAS MÉDICAS (Modo Natural)")
    print("═"*50)
    print("\nDi lo que necesites en tus propias palabras (ej: 'me duele la cabeza desde ayer')\n")
    
    while True:
        user_input = input("\n👤 Paciente: ").strip()
        if user_input.lower() in ["salir", "exit", "quit"]:
            print("\n💊 Sesión finalizada. Que mejores pronto!")
            break
            
        contexto = generar_contexto(user_input)
        respuesta = extraer_respuesta(user_input, contexto)
        
        print(f"\n🩺 Asistente: {respuesta}")

# === Ejecución ===
if __name__ == "__main__":
    chat()
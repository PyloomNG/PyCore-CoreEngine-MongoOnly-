from flask import request
from flask_socketio import SocketIO, emit, disconnect
from Service.Agentes.dental_agent import DentalAgent
import os
import threading
import time

socketio_agent = SocketIO(cors_allowed_origins="*", logger=True, engineio_logger=True)
dental_agent = DentalAgent()

sessions = {}
inactivity_timers = {}
INACTIVITY_TIMEOUT = 300  # 5 minutos de inactividad

def start_inactivity_timer(sid):
    if sid in inactivity_timers:
        inactivity_timers[sid].cancel()

    timer = threading.Timer(INACTIVITY_TIMEOUT, lambda: disconnect_client(sid))
    timer.start()
    inactivity_timers[sid] = timer

def disconnect_client(sid):
    if sid in sessions:
        print(f"⏱️ Cliente inactivo. Cerrando conexión: {sid}")
        sessions.pop(sid, None)
        inactivity_timers.pop(sid, None)
        try:
            emit('disconnect_notice', {'reason': 'inactivity'}, room=sid)
            disconnect(sid)
        except Exception as e:
            print(f"Error al desconectar cliente {sid}: {e}")

@socketio_agent.on("connect")
def handle_connect():
    sid = request.sid
    sessions[sid] = [{"role": "system", "content": dental_agent.system_prompt}]
    print(f"🔌 Nuevo cliente conectado: {sid}")
    start_inactivity_timer(sid)
    emit('connection_success', {'status': 'connected'})

@socketio_agent.on("disconnect")
def handle_disconnect():
    sid = request.sid
    sessions.pop(sid, None)
    if sid in inactivity_timers:
        inactivity_timers[sid].cancel()
        inactivity_timers.pop(sid)
    print(f"❌ Cliente desconectado: {sid}")

@socketio_agent.on("message")
def handle_message(data):
    sid = request.sid
    user_input = data.get("text", "").strip()
    
    if not user_input:
        return

    start_inactivity_timer(sid)
    session_messages = sessions.get(sid, [{"role": "system", "content": dental_agent.system_prompt}])

    try:
        result = dental_agent.process_message(session_messages, user_input)
        sessions[sid] = result["updated_messages"]
        emit("reply", {"text": result["reply"]}, room=sid)
    except Exception as e:
        print(f"Error procesando mensaje: {e}")
        emit("error", {"text": "Ocurrió un error procesando tu mensaje"}, room=sid)

@socketio_agent.on("voice_message")
def handle_voice_message(data):
    sid = request.sid
    transcript = data.get("text", "").strip()
    
    if not transcript:
        return

    start_inactivity_timer(sid)
    session_messages = sessions.get(sid, [{"role": "system", "content": dental_agent.system_prompt}])

    try:
        result = dental_agent.process_message(session_messages, transcript)
        sessions[sid] = result["updated_messages"]
        emit("voice_reply", {"text": result["reply"]}, room=sid)
    except Exception as e:
        print(f"Error procesando mensaje de voz: {e}")
        emit("error", {"text": "Error procesando tu mensaje de voz"}, room=sid)


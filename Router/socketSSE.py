from flask import Blueprint, request, jsonify, Response
from modules.Builders.dictServiceGenerator import generate_services_dict, create_import_file
import importlib
from flask_socketio import SocketIO, emit
from Router.shared import changes_lock, changes_queue
import time

# Inicializar SocketIO
socketio = SocketIO()

socket = Blueprint('socket', __name__)

# Generar servicios e importar archivos
services = generate_services_dict()
create_import_file()


def load_service(service_name):
    if service_name in services:
        module_name = services[service_name]
        module = importlib.import_module(module_name)
        return module
    return None


def handle_service_request(service_name, action, data):
    module = load_service(service_name)
    print(service_name)
    if not module:
        return jsonify({'error': 'Service not found'}), 404

    function_name = f'{action}_{service_name.lower()}'
    service_function = getattr(module, function_name, None)
    if not service_function:
        return jsonify({'error': f'{action.capitalize()} function not found'}), 404

    try:
        # Ejecuta la función de servicio con los datos
        response = service_function(data)

        try:
            # Intentar serializar la respuesta como JSON
            return jsonify(response)
        except TypeError:
            # Si no es serializable, devolver un mensaje de éxito
            return jsonify({'message': 'Éxito'})
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({'error': str(e)}), 500


# Configuración WebSocket para crear, actualizar y eliminar
@socketio.on('create')
def on_create(data):
    service = data.get('service')
    result = handle_service_request(service, 'create', data)
    emit('response', result)


@socketio.on('update')
def on_update(data):
    service = data.get('service')
    result = handle_service_request(service, 'update', data)
    emit('response', result)


@socketio.on('delete')
def on_delete(data):
    service = data.get('service')
    result = handle_service_request(service, 'delete', data)
    emit('response', result)


# Implementar SSE para `read` y `readAll`
import json


def sse_generator(service_name, action, data):
    while True:
        # Cargar el módulo del servicio
        module = load_service(service_name)
        if not module:
            yield f"data: {{'error': 'Service not found'}}\n\n"
            return

        # Obtener la función específica del servicio (por ejemplo, 'read_servicename')
        function_name = f'{action}_{service_name.lower()}'
        service_function = getattr(module, function_name, None)
        if not service_function:
            yield f"data: {{'error': '{action.capitalize()} function not found'}}\n\n"
            return

        # Revisar si hay cambios en la cola para este servicio
        with changes_lock:
            if changes_queue:
                change = changes_queue[0]  # Mirar el primer cambio sin eliminarlo aún
                if change.get("service_name") == service_name:  # Filtrar por service_name
                    changes_queue.popleft()  # Correcto para deque # Eliminar el cambio de la cola

                    try:
                        # Ejecutar la función del servicio con los datos
                        response = service_function(data)

                        # Intentar serializar la respuesta como JSON
                        try:
                            json_response = json.dumps(response)
                        except TypeError as e:
                            yield f"data: {{'error': 'Failed to serialize response: {str(e)}'}}\n\n"
                            return

                        # Notificar al cliente con la respuesta
                        yield f"data: {json_response}\n\n"
                    
                    except Exception as e:
                        yield f"data: {{'error': '{str(e)}'}}\n\n"
                        return
                else:
                    time.sleep(1)  # Esperar si no coincide
            else:
                yield ": keep-alive\n\n"
                time.sleep(30)  # Esperar si no hay cambios


@socket.route('/<service>/read', methods=['GET'])
def read(service):
    # Implementar Server-Sent Event (SSE)
    return Response(sse_generator(service, 'read', None), content_type='text/event-stream')


@socket.route('/<service>/readAll', methods=['GET'])
def readAll(service):
    # Implementar Server-Sent Event (SSE)
    return Response(sse_generator(service, 'readAll', None), content_type='text/event-stream')

@socket.route('/<service>/read/<int:id>', methods=['GET'])  # Nueva ruta para leer por ID
def readById(service, id):
    return Response(sse_generator(service, 'readAll', id), content_type='text/event-stream')
    

# Inicializar SocketIO en la app Flask
def init_app(app):
    socketio.init_app(app)


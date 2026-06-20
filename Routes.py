import os
from flask import Blueprint, request, jsonify
import datetime
from modules.Builders.dictServiceGenerator import generate_services_dict
from modules.Builders.View.objectsNames import obtener_objects
from Service.Login.login import login,register
from flask_jwt_extended import jwt_required,get_jwt_identity
#from modules.Builders.jsonViewGenerator import ruta
from modules.Builders.prueba import items
from werkzeug.utils import secure_filename
from Router.shared import changes_lock, changes_queue
import importlib
from Utils.Utils import *

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


main = Blueprint('main', __name__)


# Construye el diccionario de despacho a partir del archivo declarativo
# Interfaces/interfaces.py. Esta llamada NO escribe en disco: solo
# construye el dict en memoria. La generacion del archivo
# import_services.py es responsabilidad del script
# ``scripts/generate.py``, que debe ejecutarse explicitamente cuando se
# modifique la interfaz.
services = generate_services_dict()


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
    
def upload_multimedia(file):
    """Función para manejar la subida de archivos multimedia."""
    if file and file.filename:  # Verificar que el archivo y su nombre son válidos
        filename = secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)  # Guardar el archivo
        return file_path
    return None

@main.route('/<service>/create', methods=['POST'])
def create(service):
    data = request.form.to_dict()  # Convertir los datos del formulario a un diccionario
    if 'multimediaPath' in request.files:
        data = request.form.to_dict()  # Convertir los datos del formulario a un diccionario
        file = request.files['multimediaPath']
        print(f"Archivo recibido: {file}")  

        multimedia_path = upload_multimedia(file)
        
        if multimedia_path:
            data['multimediaPath'] = multimedia_path  # Actualizar el path en data
            print(f"Archivo guardado en: {multimedia_path}")  
        else:
            print("Error: el archivo no se guardó")
    if 'password' in data:
        data['password'] = encriptarContrasena(data['password'])
    
   
    return handle_service_request(service, 'create', data)

@main.route('/<service>/read', methods=['GET'])
def read(service):
    data= None
    return handle_service_request(service, 'read',data)

@main.route('/<service>/readbyId', methods=['GET'])
def readId(service):
    data = request.args.get('data') 
    return handle_service_request(service, 'readbyId',data)

@main.route('/<service>/readAllbyId', methods=['GET'])
def readAllId(service):
    data = request.args.get('data') 
    return handle_service_request(service, 'readAllbyId',data)


@main.route('/<service>/readAll', methods=['GET'])
def readAll(service):
    data= None
    return handle_service_request(service,'readAll',data)

@main.route('/<service>/update/<_id>', methods=['POST'])  # Recibir el ID como parámetro en la URL
def update(service, _id):  # Ahora el ID es un parámetro de la función
        # Obtener los datos del formulario
        data = request.form.to_dict()  # Convertir los datos del formulario a un diccionario

        # Manejar archivos si están presentes
        if 'multimediaPath' in request.files:
            file = request.files['c']
            print(f"Archivo recibido: {file}")

            multimedia_path = upload_multimedia(file)
            
            if multimedia_path:
                data['multimediaPath'] = multimedia_path  # Actualizar el path en data
                print(f"Archivo guardado en: {multimedia_path}")
            else:
                print("Error: el archivo no se guardó")  

        # Crear la estructura data_request
        data_request = {
            "_id": _id,  # ID recibido como parámetro
            "data": data  # Datos del formulario
        }

        # Manejar la solicitud de actualización
        return handle_service_request(service, 'update', data_request)
     

@main.route('/<service>/delete', methods=['DELETE'])
def delete(service):
    data = request.json
    return handle_service_request(service, 'delete', data)

@main.route('/login', methods=['POST'])
def login_route():
    data = request.get_json()
    return login(data)

@main.route('/register', methods=['POST'])
def post_register():
    data = request.get_json()
    return register(data)


@main.route('/viewitems',methods=['GET'])
def categoriasjson():
    data = request.args.get('data') 
    return items(data)

@main.route('/objectsname',methods=['GET'])
def obtectsname():
    return obtener_objects()

@main.route('/uploads/<filename>', methods=['GET'])
def serve_uploaded_file(filename):
    # Construir la ruta segura al archivo
    safe_filename = secure_filename(filename)
    file_path = os.path.join(UPLOAD_FOLDER, safe_filename)
    
    # Verificar que el archivo existe y está dentro del directorio permitido
    if not os.path.exists(file_path) or not os.path.isfile(file_path):
        return jsonify({'error': 'File not found'}), 404
    
    # Verificar que el archivo está dentro del directorio de uploads (seguridad)
    if not os.path.realpath(file_path).startswith(os.path.realpath(UPLOAD_FOLDER)):
        return jsonify({'error': 'Access denied'}), 403
    
    # Determinar el tipo MIME basado en la extensión del archivo
    mimetype = None
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
        mimetype = 'image/' + filename.split('.')[-1].lower()
    elif filename.lower().endswith(('.mp4', '.webm', '.ogg')):
        mimetype = 'video/' + filename.split('.')[-1].lower()
    
    # Enviar el archivo con el tipo MIME adecuado
    from flask import send_from_directory
    return send_from_directory(
        UPLOAD_FOLDER,
        safe_filename,
        mimetype=mimetype,
        as_attachment=False
    )



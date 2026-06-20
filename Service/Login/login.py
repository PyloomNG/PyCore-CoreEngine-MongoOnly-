from flask import jsonify,request
from Utils.Utils import *
from flask_jwt_extended import create_access_token
from Model.Collections import *
from modules.Builders.dictServiceGenerator import generate_services_dict
import importlib

services = generate_services_dict()

def load_service(service_name):
    if service_name in services:
        module_name = services[service_name]
        module = importlib.import_module(module_name)
        return module
    return None


def function_service(service_name,action):
    module = load_service(service_name)
    function_name = f'{action}_{service_name.lower()}'
    return getattr(module, function_name, None)


def register(data):
    persona_create=function_service('Persona','createId')
    persona_id = persona_create(data)
    data['persona_id'] = persona_id
    if 'contrasena' in data:
        data['contrasena'] = encriptarContrasena(data['contrasena'])
    usuario_create=function_service('Usuario','create')
    result = usuario_create(data)
    if result:
        return jsonify({"message": "Usuario agregado exitosamente"}), 200
    else:
        return jsonify({"error": "Error al agregar Usuario"}), 500


def validar_login(data):
    buscar = ['email', str(data.get('email'))]
    documento = buscar_campo_documento('Usuario',buscar)
    if documento:
        contrasena = documento.get("password")
        if verificar_contrasena(str(data.get('password')),contrasena) :
             return documento
    return None
             

def login(data):
    if validar_login(data):         
            document=validar_login(data)
            access_token = create_access_token(identity={'_id': str(document.get('_id'))})
            return jsonify(access_token=access_token), 200
    return jsonify({"error": "Credenciales Incorrectas"}), 401
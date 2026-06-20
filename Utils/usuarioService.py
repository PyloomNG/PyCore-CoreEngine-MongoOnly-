from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_usuario(data):
    persona_id = data.get('persona_id')
    rol_id = data.get('rol_id')
    status_id = data.get('status_id')
    return agregar_entidad(Usuario, **datos_usuario(data, persona_id, rol_id, status_id))

    
def createId_usuario(data):
    persona_id = data.get('persona_id')
    rol_id = data.get('rol_id')
    status_id = data.get('status_id')
    return agregar_entidad_id(Usuario, **datos_usuario(data, persona_id, rol_id, status_id))

def read_usuario(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Usuario')]

def readAll_usuario(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Usuario')]
    return read_all(read_data)

def readAllbyId_usuario(data):
    return read_one('Usuario',data)

def readbyId_usuario(_id):
    return read_for_id('Usuario',_id)

def update_usuario(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    persona_id = data.get('persona_id')
    rol_id = data.get('rol_id')
    status_id = data.get('status_id')
    return actualizar_entidad(_id, 'Usuario', datos_usuario(data, persona_id, rol_id, status_id))

def delete_usuario(data):
    _id=data.get('_id')
    return borrar_entidad('Usuario', _id)

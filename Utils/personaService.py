from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_persona(data):
    status_id = data.get('status_id')
    return agregar_entidad(Persona, **datos_persona(data, status_id))

    
def createId_persona(data):
    status_id = data.get('status_id')
    return agregar_entidad_id(Persona, **datos_persona(data, status_id))

def read_persona(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Persona')]

def readAll_persona(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Persona')]
    return read_all(read_data)

def readAllbyId_persona(data):
    return read_one('Persona',data)

def readbyId_persona(_id):
    return read_for_id('Persona',_id)

def update_persona(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    status_id = data.get('status_id')
    return actualizar_entidad(_id, 'Persona', datos_persona(data, status_id))

def delete_persona(data):
    _id=data.get('_id')
    return borrar_entidad('Persona', _id)

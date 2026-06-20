from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_cita(data):
    persona_id = data.get('persona_id')
    status_id = data.get('status_id')
    return agregar_entidad(Cita, **datos_cita(data, persona_id, status_id))

    
def createId_cita(data):
    persona_id = data.get('persona_id')
    status_id = data.get('status_id')
    return agregar_entidad_id(Cita, **datos_cita(data, persona_id, status_id))

def read_cita(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Cita')]

def readAll_cita(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Cita')]
    return read_all(read_data)

def readAllbyId_cita(data):
    return read_one('Cita',data)

def readbyId_cita(_id):
    return read_for_id('Cita',_id)

def update_cita(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    persona_id = data.get('persona_id')
    status_id = data.get('status_id')
    return actualizar_entidad(_id, 'Cita', datos_cita(data, persona_id, status_id))

def delete_cita(data):
    _id=data.get('_id')
    return borrar_entidad('Cita', _id)

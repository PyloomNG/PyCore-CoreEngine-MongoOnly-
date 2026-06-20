from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_pruebamam(data):
    status_id = data.get('status_id')
    return agregar_entidad(PruebaMaM, **datos_pruebamam(data, status_id))

    
def createId_pruebamam(data):
    status_id = data.get('status_id')
    return agregar_entidad_id(PruebaMaM, **datos_pruebamam(data, status_id))

def read_pruebamam(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('PruebaMaM')]

def readAll_pruebamam(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('PruebaMaM')]
    return read_all(read_data)

def readAllbyId_pruebamam(data):
    return read_one('PruebaMaM',data)

def readbyId_pruebamam(_id):
    return read_for_id('PruebaMaM',_id)

def update_pruebamam(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    status_id = data.get('status_id')
    return actualizar_entidad(_id, 'PruebaMaM', datos_pruebamam(data, status_id))

def delete_pruebamam(data):
    _id=data.get('_id')
    return borrar_entidad('PruebaMaM', _id)

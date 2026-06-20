from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_prueba(data):
    status_id = data.get('status_id')
    return agregar_entidad(Prueba, **datos_prueba(data, status_id))

    
def createId_prueba(data):
    status_id = data.get('status_id')
    return agregar_entidad_id(Prueba, **datos_prueba(data, status_id))

def read_prueba(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Prueba')]

def readAll_prueba(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Prueba')]
    return read_all(read_data)

def readAllbyId_prueba(data):
    return read_one('Prueba',data)

def readbyId_prueba(_id):
    return read_for_id('Prueba',_id)

def update_prueba(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    status_id = data.get('status_id')
    return actualizar_entidad(_id, 'Prueba', datos_prueba(data, status_id))

def delete_prueba(data):
    _id=data.get('_id')
    return borrar_entidad('Prueba', _id)

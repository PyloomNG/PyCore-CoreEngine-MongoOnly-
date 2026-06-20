from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_prueba2(data):
    status_id = data.get('status_id')
    return agregar_entidad(Prueba2, **datos_prueba2(data, status_id))

    
def createId_prueba2(data):
    status_id = data.get('status_id')
    return agregar_entidad_id(Prueba2, **datos_prueba2(data, status_id))

def read_prueba2(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Prueba2')]

def readAll_prueba2(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Prueba2')]
    return read_all(read_data)

def readAllbyId_prueba2(data):
    return read_one('Prueba2',data)

def readbyId_prueba2(data,_id):
    return read_for_id('Prueba2',_id)

def update_prueba2(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    status_id = data.get('status_id')
    return actualizar_entidad(_id, 'Prueba2', datos_prueba2(data, status_id))

def delete_prueba2(data):
    _id=data.get('_id')
    return borrar_entidad('Prueba2', _id)

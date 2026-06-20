from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_tarea(data):
    return agregar_entidad(Tarea, **datos_tarea(data))

    
def createId_tarea(data):
    return agregar_entidad_id(Tarea, **datos_tarea(data))

def read_tarea(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Tarea')]

def readAll_tarea(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Tarea')]
    return read_all(read_data)

def readAllbyId_tarea(data):
    return read_one('Tarea',data)

def readbyId_tarea(_id):
    return read_for_id('Tarea',_id)

def update_tarea(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Tarea', datos_tarea(data))

def delete_tarea(data):
    _id=data.get('_id')
    return borrar_entidad('Tarea', _id)

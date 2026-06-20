from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_prueba 2(data):
    rol_id = data.get('rol_id')
    return agregar_entidad(prueba 2, **datos_prueba 2(data, rol_id))

    
def createId_prueba 2(data):
    rol_id = data.get('rol_id')
    return agregar_entidad_id(prueba 2, **datos_prueba 2(data, rol_id))

def read_prueba 2(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('prueba 2')]

def readAll_prueba 2(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('prueba 2')]
    return read_all(read_data)

def readAllbyId_prueba 2(data):
    return read_one('prueba 2',data)

def readbyId_prueba 2(data,_id):
    return read_for_id('prueba 2',_id)

def update_prueba 2(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    rol_id = data.get('rol_id')
    return actualizar_entidad(_id, 'prueba 2', datos_prueba 2(data, rol_id))

def delete_prueba 2(data):
    _id=data.get('_id')
    return borrar_entidad('prueba 2', _id)

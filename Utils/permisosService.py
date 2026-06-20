from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_permisos(data):
    return agregar_entidad(Permisos, **datos_permisos(data))

    
def createId_permisos(data):
    return agregar_entidad_id(Permisos, **datos_permisos(data))

def read_permisos(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Permisos')]

def readAll_permisos(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Permisos')]
    return read_all(read_data)

def readAllbyId_permisos(data):
    return read_one('Permisos',data)

def readbyId_permisos(_id):
    return read_for_id('Permisos',_id)

def update_permisos(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Permisos', datos_permisos(data))

def delete_permisos(data):
    _id=data.get('_id')
    return borrar_entidad('Permisos', _id)

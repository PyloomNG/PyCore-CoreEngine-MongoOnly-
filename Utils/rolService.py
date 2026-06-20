from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_rol(data):
    return agregar_entidad(Rol, **datos_rol(data))

    
def createId_rol(data):
    return agregar_entidad_id(Rol, **datos_rol(data))

def read_rol(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Rol')]

def readAll_rol(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Rol')]
    return read_all(read_data)

def readAllbyId_rol(data):
    return read_one('Rol',data)

def readbyId_rol(_id):
    return read_for_id('Rol',_id)

def update_rol(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Rol', datos_rol(data))

def delete_rol(data):
    _id=data.get('_id')
    return borrar_entidad('Rol', _id)

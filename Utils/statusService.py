from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_status(data):
    return agregar_entidad(Status, **datos_status(data))

    
def createId_status(data):
    return agregar_entidad_id(Status, **datos_status(data))

def read_status(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Status')]

def readAll_status(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Status')]
    return read_all(read_data)

def readAllbyId_status(data):
    return read_one('Status',data)

def readbyId_status(_id):
    return read_for_id('Status',_id)

def update_status(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Status', datos_status(data))

def delete_status(data):
    _id=data.get('_id')
    return borrar_entidad('Status', _id)

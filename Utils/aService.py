from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_a(data):
    return agregar_entidad(A, **datos_a(data))

    
def createId_a(data):
    return agregar_entidad_id(A, **datos_a(data))

def read_a(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('A')]

def readAll_a(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('A')]
    return read_all(read_data)

def readAllbyId_a(data):
    return read_one('A',data)

def readbyId_a(_id):
    return read_for_id('A',_id)

def update_a(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'A', datos_a(data))

def delete_a(data):
    _id=data.get('_id')
    return borrar_entidad('A', _id)

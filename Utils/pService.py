from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_p(data):
    return agregar_entidad(P, **datos_p(data))

    
def createId_p(data):
    return agregar_entidad_id(P, **datos_p(data))

def read_p(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('P')]

def readAll_p(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('P')]
    return read_all(read_data)

def readAllbyId_p(data):
    return read_one('P',data)

def readbyId_p(_id):
    return read_for_id('P',_id)

def update_p(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'P', datos_p(data))

def delete_p(data):
    _id=data.get('_id')
    return borrar_entidad('P', _id)

from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_p2(data):
    return agregar_entidad(P2, **datos_p2(data))

    
def createId_p2(data):
    return agregar_entidad_id(P2, **datos_p2(data))

def read_p2(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('P2')]

def readAll_p2(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('P2')]
    return read_all(read_data)

def readAllbyId_p2(data):
    return read_one('P2',data)

def readbyId_p2(_id):
    return read_for_id('P2',_id)

def update_p2(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'P2', datos_p2(data))

def delete_p2(data):
    _id=data.get('_id')
    return borrar_entidad('P2', _id)

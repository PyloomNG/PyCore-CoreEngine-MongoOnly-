from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_adjunto(data):
    return agregar_entidad(Adjunto, **datos_adjunto(data))

    
def createId_adjunto(data):
    return agregar_entidad_id(Adjunto, **datos_adjunto(data))

def read_adjunto(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Adjunto')]

def readAll_adjunto(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Adjunto')]
    return read_all(read_data)

def readAllbyId_adjunto(data):
    return read_one('Adjunto',data)

def readbyId_adjunto(_id):
    return read_for_id('Adjunto',_id)

def update_adjunto(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Adjunto', datos_adjunto(data))

def delete_adjunto(data):
    _id=data.get('_id')
    return borrar_entidad('Adjunto', _id)

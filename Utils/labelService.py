from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_label(data):
    return agregar_entidad(Label, **datos_label(data))

    
def createId_label(data):
    return agregar_entidad_id(Label, **datos_label(data))

def read_label(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Label')]

def readAll_label(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Label')]
    return read_all(read_data)

def readAllbyId_label(data):
    return read_one('Label',data)

def readbyId_label(_id):
    return read_for_id('Label',_id)

def update_label(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Label', datos_label(data))

def delete_label(data):
    _id=data.get('_id')
    return borrar_entidad('Label', _id)

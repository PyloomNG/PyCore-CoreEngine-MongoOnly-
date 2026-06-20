from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_empresa(data):
    return agregar_entidad(Empresa, **datos_empresa(data))

    
def createId_empresa(data):
    return agregar_entidad_id(Empresa, **datos_empresa(data))

def read_empresa(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Empresa')]

def readAll_empresa(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Empresa')]
    return read_all(read_data)

def readAllbyId_empresa(data):
    return read_one('Empresa',data)

def readbyId_empresa(_id):
    return read_for_id('Empresa',_id)

def update_empresa(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Empresa', datos_empresa(data))

def delete_empresa(data):
    _id=data.get('_id')
    return borrar_entidad('Empresa', _id)

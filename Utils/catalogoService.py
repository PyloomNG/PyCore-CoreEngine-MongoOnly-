from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_catalogo(data):
    status_id = data.get('status_id')
    return agregar_entidad(Catalogo, **datos_catalogo(data, status_id))

    
def createId_catalogo(data):
    status_id = data.get('status_id')
    return agregar_entidad_id(Catalogo, **datos_catalogo(data, status_id))

def read_catalogo(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Catalogo')]

def readAll_catalogo(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Catalogo')]
    return read_all(read_data)

def readAllbyId_catalogo(data):
    return read_one('Catalogo',data)

def readbyId_catalogo(_id):
    return read_for_id('Catalogo',_id)

def update_catalogo(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    status_id = data.get('status_id')
    return actualizar_entidad(_id, 'Catalogo', datos_catalogo(data, status_id))

def delete_catalogo(data):
    _id=data.get('_id')
    return borrar_entidad('Catalogo', _id)

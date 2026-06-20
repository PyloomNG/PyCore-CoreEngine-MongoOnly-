from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_pruebanew(data):
    return agregar_entidad(PruebaNew, **datos_pruebanew(data))

    
def createId_pruebanew(data):
    return agregar_entidad_id(PruebaNew, **datos_pruebanew(data))

def read_pruebanew(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('PruebaNew')]

def readAll_pruebanew(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('PruebaNew')]
    return read_all(read_data)

def readAllbyId_pruebanew(data):
    return read_one('PruebaNew',data)

def readbyId_pruebanew(data,_id):
    return read_for_id('PruebaNew',_id)

def update_pruebanew(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'PruebaNew', datos_pruebanew(data))

def delete_pruebanew(data):
    _id=data.get('_id')
    return borrar_entidad('PruebaNew', _id)

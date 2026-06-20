from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_traducciones(data):
    return agregar_entidad(Traducciones, **datos_traducciones(data))

    
def createId_traducciones(data):
    return agregar_entidad_id(Traducciones, **datos_traducciones(data))

def read_traducciones(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Traducciones')]

def readAll_traducciones(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Traducciones')]
    return read_all(read_data)

def readAllbyId_traducciones(data):
    return read_one('Traducciones',data)

def readbyId_traducciones(_id):
    return read_for_id('Traducciones',_id)

def update_traducciones(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Traducciones', datos_traducciones(data))

def delete_traducciones(data):
    _id=data.get('_id')
    return borrar_entidad('Traducciones', _id)

from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_productos(data):
    return agregar_entidad(Productos, **datos_productos(data))

    
def createId_productos(data):
    return agregar_entidad_id(Productos, **datos_productos(data))

def read_productos(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Productos')]

def readAll_productos(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Productos')]
    return read_all(read_data)

def readAllbyId_productos(data):
    return read_one('Productos',data)

def readbyId_productos(_id):
    return read_for_id('Productos',_id)

def update_productos(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Productos', datos_productos(data))

def delete_productos(data):
    _id=data.get('_id')
    return borrar_entidad('Productos', _id)

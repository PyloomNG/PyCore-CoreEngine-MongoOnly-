from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_items(data):
    return agregar_entidad(Items, **datos_items(data))

def createId_items(data):
    return agregar_entidad_id(Items, **datos_items(data))

def read_items(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Items')]

def readAll_items(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Items')]
    return read_all(read_data)

def readAllbyId_items(data):
    return read_one('Items',data)

def readbyId_items(data,_id):
    return read_for_id('Items',_id)

def update_items(_id, data): 
    return actualizar_entidad(_id, 'Items', datos_items(data))

def delete_items(data):
    _id=data.get('_id')
    return borrar_entidad('Items', _id)

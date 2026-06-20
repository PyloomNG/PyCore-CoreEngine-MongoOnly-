from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_categoriaproyecto(data):
    status_id = data.get('status_id')
    return agregar_entidad(Categoriaproyecto, **datos_categoriaproyecto(data, status_id))

    
def createId_categoriaproyecto(data):
    status_id = data.get('status_id')
    return agregar_entidad_id(Categoriaproyecto, **datos_categoriaproyecto(data, status_id))

def read_categoriaproyecto(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Categoriaproyecto')]

def readAll_categoriaproyecto(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Categoriaproyecto')]
    return read_all(read_data)

def readAllbyId_categoriaproyecto(data):
    return read_one('Categoriaproyecto',data)

def readbyId_categoriaproyecto(_id):
    return read_for_id('Categoriaproyecto',_id)

def update_categoriaproyecto(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    status_id = data.get('status_id')
    return actualizar_entidad(_id, 'Categoriaproyecto', datos_categoriaproyecto(data, status_id))

def delete_categoriaproyecto(data):
    _id=data.get('_id')
    return borrar_entidad('Categoriaproyecto', _id)

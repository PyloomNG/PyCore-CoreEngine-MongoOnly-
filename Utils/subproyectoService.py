from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_subproyecto(data):
    status_id = data.get('status_id')
    categoriaproyecto_id = data.get('categoriaproyecto_id')
    return agregar_entidad(Subproyecto, **datos_subproyecto(data, status_id, categoriaproyecto_id))

    
def createId_subproyecto(data):
    status_id = data.get('status_id')
    categoriaproyecto_id = data.get('categoriaproyecto_id')
    return agregar_entidad_id(Subproyecto, **datos_subproyecto(data, status_id, categoriaproyecto_id))

def read_subproyecto(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Subproyecto')]

def readAll_subproyecto(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Subproyecto')]
    return read_all(read_data)

def readAllbyId_subproyecto(data):
    return read_one('Subproyecto',data)

def readbyId_subproyecto(_id):
    return read_for_id('Subproyecto',_id)

def update_subproyecto(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    status_id = data.get('status_id')
    categoriaproyecto_id = data.get('categoriaproyecto_id')
    return actualizar_entidad(_id, 'Subproyecto', datos_subproyecto(data, status_id, categoriaproyecto_id))

def delete_subproyecto(data):
    _id=data.get('_id')
    return borrar_entidad('Subproyecto', _id)

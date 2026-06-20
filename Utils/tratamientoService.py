from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_tratamiento(data):
    return agregar_entidad(Tratamiento, **datos_tratamiento(data))

    
def createId_tratamiento(data):
    return agregar_entidad_id(Tratamiento, **datos_tratamiento(data))

def read_tratamiento(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Tratamiento')]

def readAll_tratamiento(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Tratamiento')]
    return read_all(read_data)

def readAllbyId_tratamiento(data):
    return read_one('Tratamiento',data)

def readbyId_tratamiento(_id):
    return read_for_id('Tratamiento',_id)

def update_tratamiento(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Tratamiento', datos_tratamiento(data))

def delete_tratamiento(data):
    _id=data.get('_id')
    return borrar_entidad('Tratamiento', _id)

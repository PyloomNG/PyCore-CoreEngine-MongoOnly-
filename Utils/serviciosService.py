from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_servicios(data):
    return agregar_entidad(Servicios, **datos_servicios(data))

    
def createId_servicios(data):
    return agregar_entidad_id(Servicios, **datos_servicios(data))

def read_servicios(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Servicios')]

def readAll_servicios(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Servicios')]
    return read_all(read_data)

def readAllbyId_servicios(data):
    return read_one('Servicios',data)

def readbyId_servicios(_id):
    return read_for_id('Servicios',_id)

def update_servicios(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    return actualizar_entidad(_id, 'Servicios', datos_servicios(data))

def delete_servicios(data):
    _id=data.get('_id')
    return borrar_entidad('Servicios', _id)

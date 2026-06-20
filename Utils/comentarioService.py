from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_comentario(data):
    persona_id = data.get('persona_id')
    return agregar_entidad(Comentario, **datos_comentario(data, persona_id))

    
def createId_comentario(data):
    persona_id = data.get('persona_id')
    return agregar_entidad_id(Comentario, **datos_comentario(data, persona_id))

def read_comentario(data):
    return [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Comentario')]

def readAll_comentario(data):
    read_data= [{**doc, '_id': str(doc['_id'])} for doc in buscar_documento('Comentario')]
    return read_all(read_data)

def readAllbyId_comentario(data):
    return read_one('Comentario',data)

def readbyId_comentario(_id):
    return read_for_id('Comentario',_id)

def update_comentario(data_request): 
    _id = data_request.get('_id')
    data = data_request.get('data')
    persona_id = data.get('persona_id')
    return actualizar_entidad(_id, 'Comentario', datos_comentario(data, persona_id))

def delete_comentario(data):
    _id=data.get('_id')
    return borrar_entidad('Comentario', _id)

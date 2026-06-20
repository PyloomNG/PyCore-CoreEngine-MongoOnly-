from modules.Mongo.Util.mongo import collection_config
from modules.Mongo.Model.Manager import Collection
from bson import ObjectId

def collection_define(collection_class_selector):
    collection_class=collection_class_selector
    collection_name=collection_class.__class__.__name__
    collection_document = collection_class.get_document()
    collection_manager= Collection(collection_name,collection_document)
    return collection_manager

def mongo_find_id(nombre,buscar):
    collection = collection_config(nombre)
    result = collection.find_one({buscar[0]: buscar[1]})
    if result:
        return str(result["_id"])
    else:
        return None
  
def mongo_find(nombre,buscar):
    collection=collection_config(nombre)
    result = collection.find_one({""+buscar[0]+"": ""+buscar[1]+"",})
    return str(result)

def mongo_find_document(nombre,buscar):
    collection=collection_config(nombre)
    result = collection.find_one({""+buscar[0]+"": ""+buscar[1]+"",})
    if result:
        return result
    else:
        return None

def mongo_show(nombre):
    collection=collection_config(nombre)
    result = collection.find_one()
    return str(result)

def mongo_get(nombre):
    collection=collection_config(nombre)
    result = collection.find()
    return result


def mongo_show_all(nombre):
    collection=collection_config(nombre)
    result = collection.find()
    return str(result)

def mongo_get_by_id(nombre,_id):
    collection=collection_config(nombre)
    result = collection.find_one({'_id': ObjectId(_id)})
    if result:
        result['_id'] = str(result['_id'])
        return result

def mongo_show_by_id_namefield(nombre,_id,field):
    collection=collection_config(nombre)
    result = collection.find_one({'_id': _id})
    if result:
        result['nombre'] = str(result['nombre'])
        
    return result  


def mongo_insert(colletion_manager):
    collection=collection_config(colletion_manager.get_name())
    collection.insert_one(colletion_manager.get_document())


def mongo_insert_get_result(colletion_manager):
    collection=collection_config(colletion_manager.get_name())
    return collection.insert_one(colletion_manager.get_document())


def mongo_insert_get_id(collection_manager):
    collection = collection_config(collection_manager.get_name())
    result = collection.insert_one(collection_manager.get_document())
    return str(result.inserted_id)



def mongo_update(coleccion,_id,campos):
    collection = collection_config(coleccion)
    objectId = ObjectId(_id)
    result=collection.update_one(
            {'_id': objectId},
            {'$set': campos}
    )
    return result

def mongo_unset(coleccion, _id, campos):
    collection = collection_config(coleccion)
    objectId = ObjectId(_id)
    result = collection.update_one(
        {'_id': objectId},
        {'$unset': campos}
    )    
    return result

def mongo_delete(coleccion, _id):
    collection = collection_config(coleccion)  # Obtener la colección de MongoDB
    objectId = ObjectId(_id)  # Convertir el _id en ObjectId para la consulta
    result = collection.delete_one({'_id': objectId})
    
    return result

def mongo_insert_and_update(coleccion, _id, campo, valores):
    collection = collection_config(coleccion)
    result = collection.update_one(
        {'_id': _id},  
        {'$addToSet': {campo: {'$each': valores}}} 
    )
    return result

def mongo_pull_from_list(coleccion, _id, campo, valor):
    collection = collection_config(coleccion)
    result = collection.update_one(
        {'_id': _id},  
        {'$pull': {campo: valor}} 
    )
    return result


def get_ids_documento(coleccion, ids):
    """Busca documentos en la colección dados los IDs."""
    if not ids:
        return []  # Si no hay IDs, retorna una lista vacía
    
    collection = collection_config(coleccion)
    documents = []  # Inicializa la lista de documentos
    
    for id in ids:
        result = collection.find_one({'_id': ObjectId(id)})
        if result:
            result['_id'] = str(result['_id'])  # Convierte ObjectId a string
            documents.append(result)  # Agrega el documento a la lista
    print(documents)
    return documents

   

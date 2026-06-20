import os

import pymongo
from dotenv import load_dotenv

# Cargar .env una sola vez al importar el modulo.
load_dotenv()


def collection_config(nombre):
    """Devuelve la coleccion MongoDB indicada por `nombre`.

    La URI y el nombre de base de datos se leen de las variables de
    entorno MONGO_URI y MONGO_DB_NAME (cargadas desde .env por
    python-dotenv). Si MONGO_URI no esta definida, se usa el valor por
    defecto del localhost. Si MONGO_DB_NAME no esta definida, se usa
    'TCloud' como fallback conservador para no romper despliegues
    existentes.
    """
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
    db_name = os.getenv("MONGO_DB_NAME", "TCloud")

    client = pymongo.MongoClient(mongo_uri)
    db = client[db_name]
    collection = db[nombre]
    return collection

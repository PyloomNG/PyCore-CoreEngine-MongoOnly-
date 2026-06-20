from modules.Builders.ConstGenerator import generar_consts
generar_consts()

try:
    from Interfaces.interfaces import interfaces
except ImportError as e:
    print(f"No se pudo importar 'interfaces': {e}")
    interfaces = {}

import os

# Ruta donde se generarán los archivos de servicio
ruta_carpeta_servicio = "Service/General/Utils/"

# Función para generar el contenido del archivo de servicio
def generar_servicio(nombre_clase, atributos):
    nombre_clase_lower = nombre_clase.lower()
    campos_id = [campo for campo in atributos if campo.endswith('_id')]

    # Crear el contenido del archivo
    contenido = f"""from flask import jsonify
from Utils.Utils import *
from Model.Collections import *
from Model.const import *
from bson import ObjectId

def create_{nombre_clase_lower}(data):
"""

    # Agregar el código para extraer los campos con '_id' de los datos proporcionados
    for campo in campos_id:
        campo_sin_id = campo.replace('_id', '')
        contenido += f"    {campo_sin_id}_id = data.get('{campo}')\n"

    # Llamada a agregar_entidad con los datos y los campos _id
    contenido += f"    return agregar_entidad({nombre_clase}, **datos_{nombre_clase_lower}(data"

    # Añadir los campos _id si los hay
    if campos_id:
        contenido += f", {', '.join(campo.replace('_id', '') + '_id' for campo in campos_id)}"

    contenido += f"))\n"
    
    contenido += f"""
    
def createId_{nombre_clase_lower}(data):
"""

    # Agregar el código para extraer los campos con '_id' de los datos proporcionados
    for campo in campos_id:
        campo_sin_id = campo.replace('_id', '')
        contenido += f"    {campo_sin_id}_id = data.get('{campo}')\n"

    # Llamada a agregar_entidad con los datos y los campos _id
    contenido += f"    return agregar_entidad_id({nombre_clase}, **datos_{nombre_clase_lower}(data"

    # Añadir los campos _id si los hay
    if campos_id:
        contenido += f", {', '.join(campo.replace('_id', '') + '_id' for campo in campos_id)}"

    contenido += f"))\n"
    
    contenido += f"""
def read_{nombre_clase_lower}(data):
    return [{{**doc, '_id': str(doc['_id'])}} for doc in buscar_documento('{nombre_clase}')]
"""
    #funcion de lectura All
    contenido += f"""
def readAll_{nombre_clase_lower}(data):
    read_data= [{{**doc, '_id': str(doc['_id'])}} for doc in buscar_documento('{nombre_clase}')]
    return read_all(read_data)
"""
#funcion readall by id    
    contenido += f"""
def readAllbyId_{nombre_clase_lower}(data):
    return read_one('{nombre_clase}',data)
"""   

#funcion read by id    
    contenido += f"""
def readbyId_{nombre_clase_lower}(_id):
    return read_for_id('{nombre_clase}',_id)
"""  
 

    # Función de actualización
    contenido += f"""
def update_{nombre_clase_lower}(data_request): 
    """

    contenido += f"_id = data_request.get('_id')\n"
    contenido += f"    data = data_request.get('data')\n"
    # Agregar el código para extraer los campos con '_id' de los datos proporcionados
    for campo in campos_id:
        campo_sin_id = campo.replace('_id', '')
        contenido += f"    {campo_sin_id}_id = data.get('{campo}')\n"

    
    # Llamada a agregar_entidad con los datos y los campos _id
    contenido += f"    return actualizar_entidad(_id, '{nombre_clase}', datos_{nombre_clase_lower}(data"

    # Añadir los campos _id si los hay
    if campos_id:
        contenido += f", {', '.join(campo.replace('_id', '') + '_id' for campo in campos_id)}"

    contenido += f"))\n"

    # Función de eliminación
    contenido += f"""
def delete_{nombre_clase_lower}(data):
    _id=data.get('_id')
    return borrar_entidad('{nombre_clase}', _id)
"""

    return contenido

# Función para generar archivos de servicio para todas las interfaces
def generar_archivos_servicio():
    if not os.path.exists(ruta_carpeta_servicio):
        os.makedirs(ruta_carpeta_servicio)
    
    for nombre_clase, atributos in interfaces.items():
        contenido = generar_servicio(nombre_clase, atributos)
        ruta_archivo = os.path.join(ruta_carpeta_servicio, f"{nombre_clase.lower()}Service.py")
        
        with open(ruta_archivo, "w") as archivo:
            archivo.write(contenido)


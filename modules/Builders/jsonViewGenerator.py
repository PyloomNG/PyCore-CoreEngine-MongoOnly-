import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
import json
import requests  
from Model.Collections import *
from Service.General.Utils.import_services import *



try:
    from Interfaces.interfaces import interfaces
except ImportError as e:
    print(f"No se pudo importar 'interfaces': {e}")
    interfaces = {}

ruta_carpeta = "../../AppFiles/static/assets/json"  # Cambia esto a la ruta deseada
nombre_archivo_json = "resultado.json"
ruta_archivo_json = os.path.join(ruta_carpeta, nombre_archivo_json)

def obtener_funcion_lectura(campo):
    if campo.endswith("_id"):
        nombre_funcion = f"read_{campo[:-3]}"
    elif campo.endswith("[]"):
        nombre_funcion = f"read_{campo[:-2]}"
    else:
        return None
    
    funcion = globals().get(nombre_funcion)
    return funcion

# Función para obtener los valores de una colección usando la función de lectura
def obtener_valores(funcion_lectura):
    resultados = funcion_lectura("")
    return [
        {**item, "_id": str(item["_id"])} if "_id" in item else item
        for item in resultados
    ]

def obtener_valores_api(api_url):
    # Define los headers con la API Key
    headers = {
        'x-api-key': '821303c9-yyqr-1860-vt4t'
    }
    
    try:
        response = requests.get(api_url, headers=headers)
        response.raise_for_status()  # Lanza un error para códigos de estado HTTP 4xx/5xx
        json_response = response.json()  # Asumiendo que la respuesta es JSON
        
        # Retorna solo el contenido de 'data'
        return json_response.get('data', [])
    except requests.RequestException as e:
        print(f"Error al obtener datos de la API: {e}")
        return []

# Función para generar el JSON final
def generar_json(interfaces):
    resultado = {}

    for entidad, campos in interfaces.items():
        resultado[entidad] = []
        
        # Creamos un diccionario para cada entidad
        entidad_objeto = {}
        for campo in campos:
            if campo == "lista_id":
                # Aquí deberías poner la URL de tu API para obtener los datos
                api_url = "https://nodo.com.ec/nodoads/dev/api/v2/stores/0/0"  # Cambia esto a la URL real
                
                entidad_objeto[campo] = obtener_valores_api(api_url)
            else:
                funcion_lectura = obtener_funcion_lectura(campo)
                if funcion_lectura:
                    entidad_objeto[campo] = obtener_valores(funcion_lectura)
                else:
                    entidad_objeto[campo] = ""

        resultado[entidad].append(entidad_objeto)

    return resultado


def generar_json_create(interfaces):
    resultado = {}

    for entidad, campos in interfaces.items():
        resultado[entidad] = []
        entidad_objeto = {}
        for campo in campos:
            entidad_objeto[campo] = ""
            
        resultado[entidad].append(entidad_objeto)

    return resultado



def ruta():
    return generar_json(interfaces)

def guardar_json():
    json_resultado = generar_json(interfaces)
    os.makedirs(ruta_carpeta, exist_ok=True)
    with open(ruta_archivo_json, "w") as archivo:
        json.dump(json_resultado, archivo, indent=4)

guardar_json()

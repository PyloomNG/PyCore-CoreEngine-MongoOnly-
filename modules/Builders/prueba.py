import sys
import os
import json
from bson import ObjectId

# Agrega la ruta a los módulos
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from Model.Collections import *
from Service.General.Utils.import_services import *

# Intenta importar las interfaces
try:
    from Interfaces.interfaces import interfaces
except ImportError as e:
    print(f"No se pudo importar 'interfaces': {e}")
    interfaces = {}

# Configuración de la ruta para el archivo JSON
ruta_carpeta = "AppFiles/static/json"
nombre_archivo_json = "prueba.json"
ruta_archivo_json = os.path.join(ruta_carpeta, nombre_archivo_json)

def obtener_funcion_lectura(campo):
    """Devuelve la función adecuada para leer por ID o por array de IDs."""
    if campo.endswith("_id"):
        nombre_funcion = f"readById_{campo[:-3]}"
    elif campo.endswith("[]"):
        nombre_funcion = f"readById_{campo[:-2]}"
    else:
        return None

    funcion = globals().get(nombre_funcion)
    if not funcion:
        print(f"No se encontró la función de lectura: {nombre_funcion}")
    return funcion

def obtener_funcion_lectura_all(campo):
    """Devuelve la función adecuada para leer por ID o por array de IDs."""
    if campo.endswith("_id"):
        nombre_funcion = f"read_{campo[:-3]}"
    elif campo.endswith("_ids"):
        nombre_funcion = f"read_{campo[:-4]}"
    else:
        return None

    funcion = globals().get(nombre_funcion)
    if not funcion:
        print(f"No se encontró la función de lectura: {nombre_funcion}")
    return funcion


def obtener_valor_por_id(funcion_lectura, id_valor):
    """Obtiene un documento por su ID usando la función de lectura correspondiente."""
    if not id_valor:
        return None
    resultado = funcion_lectura(str(id_valor))
    
    if resultado:
        return resultado
    else:
        print(f"No se encontró el valor para ID: {id_valor}")
        return None

def obtener_valores_por_ids(funcion_lectura, ids):
    """Obtiene los documentos correspondientes a un arreglo de IDs."""
    resultados = []
    if ids and isinstance(ids, list):
        for id_valor in ids:
            resultado = obtener_valor_por_id(funcion_lectura, id_valor)
            if resultado:
                resultados.append(resultado)
    return resultados

def procesar_campo_como_lista(campo_valor):
    """Convierte el valor de un campo de cadena a lista, eliminando caracteres indeseados."""
    # Eliminar corchetes y comillas
    campo_valor = campo_valor.replace('[', '').replace(']', '').replace('"', '').replace("'", '')
    
    # Dividir la cadena en elementos usando la coma como separador y limpiar espacios
    elementos = [elem.strip() for elem in campo_valor.split(',') if elem.strip()]
    
    return elementos


def generar_json_create_object(interfaces,nombre_interfaz):
    resultado = {}
    if nombre_interfaz in interfaces:
        # Obtener los campos de la interfaz
        campos = interfaces[nombre_interfaz]
        entidad_objeto = {}
        for campo in campos:
            if(campo.endswith("_ids") or campo.endswith("_id")):
                funcion = obtener_funcion_lectura_all(campo)
                if funcion:
                    entidad_objeto[campo]=funcion("")
            else:
                entidad_objeto[campo]=""
        resultado[nombre_interfaz] = [entidad_objeto]

    return resultado

def generar_json_create(interfaces,nombre_interfaz):
    resultado = {}
    # Verificar si la interfaz existe en el diccionario de interfaces
    if nombre_interfaz in interfaces:
        # Obtener los campos de la interfaz
        campos = interfaces[nombre_interfaz]
        # Crear un objeto para la interfaz
        entidad_objeto = {}
        for campo in campos:
            if(campo != "_id"):
                entidad_objeto[campo] = ""  # Inicializar cada campo con una cadena vacía
        # Agregar el objeto al resultado
        resultado[nombre_interfaz] = [entidad_objeto]

    return resultado
                   

                
            
        

def procesar_entidad(categoria, campos):
    """Procesa una entidad recursivamente para manejar campos que son listas y campos con IDs."""
    entidad_objeto = {}

    for campo in campos:
        
        campo_normalizado = campo[:-2] if campo.endswith("[]") else campo
        valor_campo = categoria.get(campo_normalizado)
        # Verificar si el valor del campo contiene una cadena con estructura de lista
        if (isinstance(valor_campo, str) and valor_campo.strip().startswith('[') and valor_campo.strip().endswith(']')):
            #print(f"{campo}{campo_normalizado}:{valor_campo}")
            if not campo.endswith("[]"):
                campo += "[]"
            funcion_lectura = obtener_funcion_lectura(campo)
            if funcion_lectura:
                
                valor_campo = procesar_campo_como_lista(valor_campo)  # Asegúrate de que esto retorne una lista
                if isinstance(valor_campo, list):
                    # Aquí se obtiene el valor por IDs
                    entidad_objeto[campo_normalizado] = obtener_valores_por_ids(funcion_lectura, valor_campo)
                    # Procesar cada elemento como entidad
                    for idx, item in enumerate(entidad_objeto[campo_normalizado]):
                        # Asegúrate de que 'item' sea un diccionario antes de procesarlo
                        if isinstance(item, dict):
                            entidad_objeto[campo_normalizado][idx] = procesar_entidad(item, item.keys())
                else:
                    entidad_objeto[campo_normalizado] = None  # Si no es lista, asignar None
            else:
                entidad_objeto[campo_normalizado] = valor_campo

        # Manejo de campos que terminan en _id
        elif campo.endswith("_id") and len(campo) > 3:
            funcion_lectura = obtener_funcion_lectura(campo_normalizado)
            if funcion_lectura and isinstance(valor_campo, str) and len(valor_campo) == 24:  # Validar ID
                valor_id = obtener_valor_por_id(funcion_lectura, valor_campo)
                entidad_objeto[campo_normalizado] = procesar_entidad(valor_id, valor_id.keys()) if valor_id else None
            else:
                entidad_objeto[campo_normalizado] = None  # Asignar None si no es válido
        else:
            entidad_objeto[campo_normalizado] = str(valor_campo)

    return entidad_objeto


def generar_json(interfaces, nombre_interfaz):
    """Genera el JSON final basado en la interfaz, procesando recursivamente los campos."""
    resultado = {}

    if nombre_interfaz in interfaces:
        resultado[nombre_interfaz] = []

        # Obtener la función de lectura principal
        funcion_lectura_principal = globals().get(f"read_{nombre_interfaz.lower()}")
        if not funcion_lectura_principal:
            print(f"No se encontró la función de lectura para la interfaz: {nombre_interfaz}")
            return {}

        # Obtener las categorías principales
        categorias_principales = funcion_lectura_principal("")
        entidad_objeto = {}
        for categoria in categorias_principales:
           entidad_objeto[campo] = ""
        resultado[categoria].append(entidad_objeto)
    return resultado




def generar_json_prueba(interfaces):
    return  generar_json(interfaces, 'Persona')



def items(data):
    return generar_json_create_object(interfaces,data)
    #return generar_json_create(interfaces,data) 

def guardar_json():
    """Guarda el JSON generado en un archivo."""
    json_resultado = generar_json(interfaces, 'Categorias')
    os.makedirs(ruta_carpeta, exist_ok=True)
    with open(ruta_archivo_json, "w") as archivo:
        json.dump(json_resultado, archivo, indent=4)

# Ejecutar la función para guardar el JSON
guardar_json()

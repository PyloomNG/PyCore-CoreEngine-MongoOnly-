from modules.Builders.InterfacesGenerator import InterfaceCreate
InterfaceCreate()

try:
    from Interfaces.interfaces import interfaces
except ImportError as e:
    print(f"No se pudo importar 'interfaces': {e}")
    # Manejar el error o proporcionar un valor predeterminado para `interfaces`
    interfaces = {}  

import os

# Definir la ruta del archivo en el ámbito global
ruta_carpeta = "Model"
ruta_archivo = os.path.join(ruta_carpeta, "Collections.py")

def crear_clase(nombre_clase, atributos):
    # Definir la clase en formato string con init y get_document
    clase_str = f"class {nombre_clase}:\n"
    clase_str += "    def __init__(self, {}):\n".format(
        ", ".join([f"{atributo}" for atributo in atributos])
    )
    for atributo in atributos:
        clase_str += f"        self.{atributo} = {atributo}\n"
    
    clase_str += "\n    def get_document(self):\n"
    clase_str += "        return {\n"
    for atributo in atributos:
        clase_str += f"            '{atributo}': self.{atributo},\n"
    clase_str += "        }\n\n"
    
    return clase_str

def generar_clases_en_archivo():
    # Verificar si la carpeta existe, si no, crearla
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta)
    
    # Crear el archivo y escribir las clases
    with open(ruta_archivo, "w") as archivo_escritura:
        for nombre_clase, atributos in interfaces.items():
            clase_str = crear_clase(nombre_clase, atributos)
            archivo_escritura.write(clase_str)

from modules.Builders.InterfacesGenerator import InterfaceCreate
InterfaceCreate()

try:
    from Interfaces.interfaces import interfaces
except ImportError as e:
    print(f"No se pudo importar 'interfaces': {e}")
    # Manejar el error o proporcionar un valor predeterminado para `interfaces`
    interfaces = {}  

import os

# Definir la ruta del archivo en el ámbito global
ruta_carpeta = "Model"
ruta_archivo = os.path.join(ruta_carpeta, "Collections.py")

def crear_clase(nombre_clase, atributos):
    # Definir la clase en formato string con init y get_document
    clase_str = f"class {nombre_clase}:\n"
    
    init_args = []
    for atributo in atributos:
        # Detectar si el atributo es una lista
        if atributo.endswith("_ids"):
            attr_name = atributo  # Quitar los corchetes para el nombre del atributo
            init_args.append(f"{attr_name}")  # Valor por defecto para listas
        else:
            init_args.append(f"{atributo}")
    
    clase_str += "    def __init__(self, {}):\n".format(", ".join(init_args))
    
    for atributo in atributos:
        if atributo.endswith("_ids"):
            attr_name = atributo
            clase_str += f"        self.{attr_name} = {attr_name}\n"
        else:
            clase_str += f"        self.{atributo} = {atributo}\n"
    
    clase_str += "\n    def get_document(self):\n"
    clase_str += "        document = {\n"
    
    for atributo in atributos:
        if atributo.endswith("_ids"):
            attr_name = atributo
            clase_str += f"            '{attr_name}': \"[\"+self.{attr_name}+\"]\",\n"
        else:
            clase_str += f"            '{atributo}': \"\"+ self.{atributo}+\"\",\n"
    
    clase_str += "        }\n"
    clase_str += "        return document\n"
    
    return clase_str

def generar_clases_en_archivo():
    # Verificar si la carpeta existe, si no, crearla
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta)
    
    # Crear el archivo y escribir las clases
    with open(ruta_archivo, "w") as archivo_escritura:
        for nombre_clase, atributos in interfaces.items():
            clase_str = crear_clase(nombre_clase, atributos)
            archivo_escritura.write(clase_str)

# Ejecutar la función para generar las clases en el archivo
generar_clases_en_archivo()

from modules.Builders.ClassGenerator import generar_clases_en_archivo
generar_clases_en_archivo()

try:
    from Interfaces.interfaces import interfaces
    interfaces = interfaces
except ImportError as e:
    print(f"No se pudo importar 'interfaces': {e}")
    # Manejar el error o proporcionar un valor predeterminado para `interfaces`
    interfaces = {}  

import os


def generar_funciones(interfaces):
    codigo = ""
    for interface, campos in interfaces.items():
        # Definir la firma de la función con los argumentos adicionales si los campos terminan en _id
        argumentos_adicionales = [campo for campo in campos if campo.endswith('_id')]
        nombre_funcion = f"def datos_{interface.lower()}(data"
        
        if argumentos_adicionales:
            nombre_funcion += ', ' + ', '.join(argumentos_adicionales)
        
        nombre_funcion += '):\n'
        codigo += nombre_funcion
        
        # Generar el diccionario de datos
        codigo += f"\tdatos_{interface.lower()} = {{\n"
        for campo in campos:
            if campo.endswith('_id'):
                # Campos que terminan en _id se pasan como argumentos
                codigo += f"\t\t'{campo}': str({campo}),\n"
            elif campo.endswith('[]') :
                
                codigo += f"\t\t'{campo}': str(data.get('{campo}')),\n"
            else:
                # Otros campos se obtienen de 'data'
                codigo += f"\t\t'{campo}': str(data.get('{campo}')),\n"
        
        codigo += "\t}\n"
        codigo += f"\treturn datos_{interface.lower()}\n\n"
    
    return codigo

def generar_consts():
    codigo_generado = generar_funciones(interfaces)
    ruta_archivo = os.path.join("Model", "Const.py")
    os.makedirs("Model", exist_ok=True)
    with open(ruta_archivo, "w") as archivo:
        archivo.write(codigo_generado)
    print(f"Archivo const.py generado con éxito en {ruta_archivo}.")


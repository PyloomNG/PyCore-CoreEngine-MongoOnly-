from modules.Builders.FrontEndRoutesGenerator import save_routes_to_file

#save_routes_to_file()

try:
    from Interfaces.interfaces import interfaces
except ImportError as e:
    print(f"No se pudo importar 'interfaces': {e}")
    
    interfaces = {}  

import os

def generate_services_dict():
    services = {}
    
    for nombre_clase in interfaces.keys():
        
        servicio_nombre = f"{nombre_clase.lower()}Service"
        services[nombre_clase] = f"Service.General.Utils.{servicio_nombre}"
    
    return services

def create_import_file():
    # Generar el diccionario de servicios
    services_dict = generate_services_dict()
    
    # Definir la ruta donde se creará el archivo
    output_dir = "Service/General/Utils"  # Cambia esto por la ruta deseada
    os.makedirs(output_dir, exist_ok=True)  # Crear el directorio si no existe
    
    # Definir la ruta completa del archivo
    output_path = os.path.join(output_dir, 'import_services.py')
    
    # Crear y escribir el archivo
    with open(output_path, 'w') as f:
        f.write("# Automatically generated imports\n")
        for class_name, module_path in services_dict.items():
            f.write(f"from {module_path} import *\n")
    
    print(f"Archivo de importación generado en: {output_path}")
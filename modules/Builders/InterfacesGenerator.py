import os

def InterfaceCreate():
    directorio = "Interfaces"
    archivo = os.path.join(directorio, "interfaces.py")
    
    # Verificar si el directorio existe; si no, crearlo
    if not os.path.exists(directorio):
        os.makedirs(directorio)
        print(f"Directorio '{directorio}' creado.")
    
    # Verificar si el archivo existe; si no, crearlo y agregar contenido predeterminado
    if not os.path.isfile(archivo):
        with open(archivo, "w") as f:
            f.write("interfaces = {}\n")
        print(f"Archivo '{archivo}' creado.")
    

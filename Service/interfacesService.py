import ast
import os

# Ruta al archivo interfaces.py
INTERFACES_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'Interfaces', 'interfaces.py')

# Función para leer el archivo interfaces.py y obtener el diccionario
def load_interfaces():
    with open(INTERFACES_FILE, 'r') as file:
        content = file.read()
        # Extraer el diccionario del archivo
        interfaces = ast.literal_eval(content.split('=', 1)[1].strip())
        return interfaces

# Función para guardar el diccionario en el archivo interfaces.py
def save_interfaces(interfaces):
    with open(INTERFACES_FILE, 'w') as file:
        file.write(f"interfaces = {interfaces}")


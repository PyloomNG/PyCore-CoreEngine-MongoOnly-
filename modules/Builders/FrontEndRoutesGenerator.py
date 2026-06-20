
try:
    from Interfaces.interfaces import interfaces
except ImportError as e:
    print(f"No se pudo importar 'interfaces': {e}")
    # Manejar el error o proporcionar un valor predeterminado para `interfaces`
    interfaces = {}  

OUTPUT_FILE_PATH = 'Router/FrontEndRoutes.py'

def generate_routes_code(interfaces):
    """
    Genera el código para las rutas dinámicas basado en las interfaces proporcionadas.
    """
    routes_code = """
from flask import Blueprint, render_template, send_from_directory

# Crear un Blueprint llamado 'frontEnd'
frontEnd = Blueprint('frontEnd', __name__,
                      static_folder='../AppFiles/static', 
                      template_folder='../AppFiles/templates')

"""

    for interface_name in interfaces.keys():
        route_name = interface_name.lower()
        routes_code += f"""
@frontEnd.route('/{route_name}')
def {route_name}():
    return render_template('base.html')
"""

    routes_code+="""
@frontEnd.route('/')
def index():
    return render_template('index.html')
"""



    routes_code += """
@frontEnd.route('sidebar.json')
def menu_json():
    return send_from_directory('AppFiles/static/assets/json', 'rutasGenerales.json')

@frontEnd.route('add.json')
def add_json():
    return send_from_directory('AppFiles/static/assets/json', 'resultado.json')
"""



    return routes_code

def save_routes_to_file():
    routes_code=generate_routes_code(interfaces)
    with open(OUTPUT_FILE_PATH, 'w') as file:
        file.write(routes_code)
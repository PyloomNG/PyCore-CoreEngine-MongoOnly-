from flask import Blueprint, request, jsonify
from Service.interfacesService import load_interfaces, save_interfaces

# Crear el Blueprint para las rutas de interfaces
interfaces_bp = Blueprint('interfaces', __name__, url_prefix='/api/interfaces')

# Función para crear una nueva interfaz
def create_interface(interface_name, fields):
    interfaces = load_interfaces()
    if interface_name in interfaces:
        return False  # La interfaz ya existe
    interfaces[interface_name] = fields
    save_interfaces(interfaces)
    return True

# Función para modificar un campo de una interfaz
def modify_field(interface_name, old_field_name, new_field_name):
    interfaces = load_interfaces()
    
    if interface_name in interfaces:
        if old_field_name in interfaces[interface_name]:
            # Reemplazar el campo antiguo por el nuevo
            index = interfaces[interface_name].index(old_field_name)
            interfaces[interface_name][index] = new_field_name
            save_interfaces(interfaces)
            return True
        else:
            return False  # El campo antiguo no existe
    else:
        return False  # La interfaz no existe

# Función para eliminar una interfaz completa
def delete_interface(interface_name):
    interfaces = load_interfaces()
    
    if interface_name in interfaces:
        # Eliminar la interfaz
        del interfaces[interface_name]
        save_interfaces(interfaces)
        return True
    else:
        return False  # La interfaz no existe

# Función para modificar una interfaz completa
def modify_interface(interface_name, new_fields):
    interfaces = load_interfaces()
    
    if interface_name in interfaces:
        # Reemplazar todos los campos de la interfaz
        interfaces[interface_name] = new_fields
        save_interfaces(interfaces)
        return True
    else:
        return False  # La interfaz no existe

# Ruta para obtener la estructura de interfaces
@interfaces_bp.route('/', methods=['GET'])
def get_interfaces():
    interfaces = load_interfaces()
    return jsonify(interfaces)

@interfaces_bp.route('/<string:interface_name>', methods=['GET'])
def get_interface(interface_name):
    interfaces = load_interfaces()
    
    # Verifica si la interfaz existe
    if interface_name in interfaces:
        return jsonify({interface_name: interfaces[interface_name]})
    else:
        return jsonify({"error": "Interfaz no encontrada"}), 404

# Ruta para agregar un campo a una interfaz
@interfaces_bp.route('/add', methods=['POST'])
def add_field():
    data = request.json
    interface_name = data.get('interface')
    field_name = data.get('field')

    interfaces = load_interfaces()

    if interface_name in interfaces:
        interfaces[interface_name].append(field_name)
        save_interfaces(interfaces)  # Guardar los cambios en el archivo
        return jsonify({"message": "Campo agregado correctamente"}), 200
    else:
        return jsonify({"error": "Interfaz no encontrada"}), 404

# Ruta para eliminar un campo de una interfaz
@interfaces_bp.route('/remove', methods=['POST'])
def remove_field():
    data = request.json
    interface_name = data.get('interface')
    field_name = data.get('field')

    interfaces = load_interfaces()

    if interface_name in interfaces and field_name in interfaces[interface_name]:
        interfaces[interface_name].remove(field_name)
        save_interfaces(interfaces)  # Guardar los cambios en el archivo
        return jsonify({"message": "Campo eliminado correctamente"}), 200
    else:
        return jsonify({"error": "Interfaz o campo no encontrado"}), 404

# Ruta para crear una nueva interfaz
@interfaces_bp.route('/create', methods=['POST'])
def create_new_interface():
    data = request.json
    interface_name = data.get('interface')
    fields = data.get('fields')

    if not interface_name or not fields:
        return jsonify({"error": "Se requieren 'interface' y 'fields'"}), 400

    if create_interface(interface_name, fields):
        return jsonify({"message": f"Interfaz '{interface_name}' creada correctamente"}), 201
    else:
        return jsonify({"error": f"La interfaz '{interface_name}' ya existe"}), 400

# Ruta para eliminar una interfaz completa
@interfaces_bp.route('/delete', methods=['POST'])
def delete_interface_route():
    data = request.json
    interface_name = data.get('interface')

    if not interface_name:
        return jsonify({"error": "Se requiere el nombre de la interfaz"}), 400

    if delete_interface(interface_name):
        return jsonify({"message": f"Interfaz '{interface_name}' eliminada correctamente"}), 200
    else:
        return jsonify({"error": f"La interfaz '{interface_name}' no existe"}), 404

# Ruta para modificar una interfaz completa
@interfaces_bp.route('/modify', methods=['POST'])
def modify_interface_route():
    data = request.json
    interface_name = data.get('interface')
    new_fields = data.get('fields')

    if not interface_name or not new_fields:
        return jsonify({"error": "Se requieren 'interface' y 'fields'"}), 400

    if modify_interface(interface_name, new_fields):
        return jsonify({"message": f"Interfaz '{interface_name}' modificada correctamente"}), 200
    else:
        return jsonify({"error": f"La interfaz '{interface_name}' no existe"}), 404
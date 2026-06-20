try:
    from Interfaces.interfaces import interfaces
except ImportError as e:
    print(f"No se pudo importar 'interfaces': {e}")
    interfaces = {}

def obtener_objects():
    return list(interfaces.keys())
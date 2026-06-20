class Persona:
    def __init__(self, nombre, apellido, status_id, multimediaPath):
        self.nombre = nombre
        self.apellido = apellido
        self.status_id = status_id
        self.multimediaPath = multimediaPath

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'apellido': ""+ self.apellido+"",
            'status_id': ""+ self.status_id+"",
            'multimediaPath': ""+ self.multimediaPath+"",
        }
        return document
class Status:
    def __init__(self, nombre, fecha_creacion):
        self.nombre = nombre
        self.fecha_creacion = fecha_creacion

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'fecha_creacion': ""+ self.fecha_creacion+"",
        }
        return document
class Rol:
    def __init__(self, nombre):
        self.nombre = nombre

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
        }
        return document
class Permisos:
    def __init__(self, nombre, fecha):
        self.nombre = nombre
        self.fecha = fecha

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'fecha': ""+ self.fecha+"",
        }
        return document
class Cita:
    def __init__(self, nombre, persona_id, status_id, tratamiento_ids):
        self.nombre = nombre
        self.persona_id = persona_id
        self.status_id = status_id
        self.tratamiento_ids = tratamiento_ids

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'persona_id': ""+ self.persona_id+"",
            'status_id': ""+ self.status_id+"",
            'tratamiento_ids': "["+self.tratamiento_ids+"]",
        }
        return document
class Tratamiento:
    def __init__(self, nombre):
        self.nombre = nombre

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
        }
        return document
class Productos:
    def __init__(self, nombre, precio, inventario):
        self.nombre = nombre
        self.precio = precio
        self.inventario = inventario

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'precio': ""+ self.precio+"",
            'inventario': ""+ self.inventario+"",
        }
        return document
class Servicios:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'precio': ""+ self.precio+"",
        }
        return document
class Catalogo:
    def __init__(self, nombre, status_id, productos_ids, servicios_ids):
        self.nombre = nombre
        self.status_id = status_id
        self.productos_ids = productos_ids
        self.servicios_ids = servicios_ids

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'status_id': ""+ self.status_id+"",
            'productos_ids': "["+self.productos_ids+"]",
            'servicios_ids': "["+self.servicios_ids+"]",
        }
        return document
class Traducciones:
    def __init__(self, nombre, idioma, valor):
        self.nombre = nombre
        self.idioma = idioma
        self.valor = valor

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'idioma': ""+ self.idioma+"",
            'valor': ""+ self.valor+"",
        }
        return document
class Label:
    def __init__(self, nombre, traducciones_ids, valor):
        self.nombre = nombre
        self.traducciones_ids = traducciones_ids
        self.valor = valor

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'traducciones_ids': "["+self.traducciones_ids+"]",
            'valor': ""+ self.valor+"",
        }
        return document
class Empresa:
    def __init__(self, nombre, multimediaPath, descripcion, persona_ids):
        self.nombre = nombre
        self.multimediaPath = multimediaPath
        self.descripcion = descripcion
        self.persona_ids = persona_ids

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'multimediaPath': ""+ self.multimediaPath+"",
            'descripcion': ""+ self.descripcion+"",
            'persona_ids': "["+self.persona_ids+"]",
        }
        return document
class Comentario:
    def __init__(self, comentario, fecha, persona_id):
        self.comentario = comentario
        self.fecha = fecha
        self.persona_id = persona_id

    def get_document(self):
        document = {
            'comentario': ""+ self.comentario+"",
            'fecha': ""+ self.fecha+"",
            'persona_id': ""+ self.persona_id+"",
        }
        return document
class Categoriaproyecto:
    def __init__(self, nombre, status_id):
        self.nombre = nombre
        self.status_id = status_id

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'status_id': ""+ self.status_id+"",
        }
        return document
class Adjunto:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'tipo': ""+ self.tipo+"",
        }
        return document
class Tarea:
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'descripcion': ""+ self.descripcion+"",
        }
        return document
class Subproyecto:
    def __init__(self, nombre, descripcion, multimediaPath, deploylist, status_id, persona_ids, categoriaproyecto_id, tarea_ids, comentario_ids, adjunto_ids):
        self.nombre = nombre
        self.descripcion = descripcion
        self.multimediaPath = multimediaPath
        self.deploylist = deploylist
        self.status_id = status_id
        self.persona_ids = persona_ids
        self.categoriaproyecto_id = categoriaproyecto_id
        self.tarea_ids = tarea_ids
        self.comentario_ids = comentario_ids
        self.adjunto_ids = adjunto_ids

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'descripcion': ""+ self.descripcion+"",
            'multimediaPath': ""+ self.multimediaPath+"",
            'deploylist': ""+ self.deploylist+"",
            'status_id': ""+ self.status_id+"",
            'persona_ids': "["+self.persona_ids+"]",
            'categoriaproyecto_id': ""+ self.categoriaproyecto_id+"",
            'tarea_ids': "["+self.tarea_ids+"]",
            'comentario_ids': "["+self.comentario_ids+"]",
            'adjunto_ids': "["+self.adjunto_ids+"]",
        }
        return document
class Usuario:
    def __init__(self, nombre, persona_id, rol_id, status_id, email, password):
        self.nombre = nombre
        self.persona_id = persona_id
        self.rol_id = rol_id
        self.status_id = status_id
        self.email = email
        self.password = password

    def get_document(self):
        document = {
            'nombre': ""+ self.nombre+"",
            'persona_id': ""+ self.persona_id+"",
            'rol_id': ""+ self.rol_id+"",
            'status_id': ""+ self.status_id+"",
            'email': ""+ self.email+"",
            'password': ""+ self.password+"",
        }
        return document

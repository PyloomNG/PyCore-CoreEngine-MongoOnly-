def datos_persona(data, status_id):
	datos_persona = {
		'nombre': str(data.get('nombre')),
		'apellido': str(data.get('apellido')),
		'status_id': str(status_id),
		'multimediaPath': str(data.get('multimediaPath')),
	}
	return datos_persona

def datos_status(data):
	datos_status = {
		'nombre': str(data.get('nombre')),
		'fecha_creacion': str(data.get('fecha_creacion')),
	}
	return datos_status

def datos_rol(data):
	datos_rol = {
		'nombre': str(data.get('nombre')),
	}
	return datos_rol

def datos_permisos(data):
	datos_permisos = {
		'nombre': str(data.get('nombre')),
		'fecha': str(data.get('fecha')),
	}
	return datos_permisos

def datos_cita(data, persona_id, status_id):
	datos_cita = {
		'nombre': str(data.get('nombre')),
		'persona_id': str(persona_id),
		'status_id': str(status_id),
		'tratamiento_ids': str(data.get('tratamiento_ids')),
	}
	return datos_cita

def datos_tratamiento(data):
	datos_tratamiento = {
		'nombre': str(data.get('nombre')),
	}
	return datos_tratamiento

def datos_productos(data):
	datos_productos = {
		'nombre': str(data.get('nombre')),
		'precio': str(data.get('precio')),
		'inventario': str(data.get('inventario')),
	}
	return datos_productos

def datos_servicios(data):
	datos_servicios = {
		'nombre': str(data.get('nombre')),
		'precio': str(data.get('precio')),
	}
	return datos_servicios

def datos_catalogo(data, status_id):
	datos_catalogo = {
		'nombre': str(data.get('nombre')),
		'status_id': str(status_id),
		'productos_ids': str(data.get('productos_ids')),
		'servicios_ids': str(data.get('servicios_ids')),
	}
	return datos_catalogo

def datos_traducciones(data):
	datos_traducciones = {
		'nombre': str(data.get('nombre')),
		'idioma': str(data.get('idioma')),
		'valor': str(data.get('valor')),
	}
	return datos_traducciones

def datos_label(data):
	datos_label = {
		'nombre': str(data.get('nombre')),
		'traducciones_ids': str(data.get('traducciones_ids')),
		'valor': str(data.get('valor')),
	}
	return datos_label

def datos_empresa(data):
	datos_empresa = {
		'nombre': str(data.get('nombre')),
		'multimediaPath': str(data.get('multimediaPath')),
		'descripcion': str(data.get('descripcion')),
		'persona_ids': str(data.get('persona_ids')),
	}
	return datos_empresa

def datos_comentario(data, persona_id):
	datos_comentario = {
		'comentario': str(data.get('comentario')),
		'fecha': str(data.get('fecha')),
		'persona_id': str(persona_id),
	}
	return datos_comentario

def datos_categoriaproyecto(data, status_id):
	datos_categoriaproyecto = {
		'nombre': str(data.get('nombre')),
		'status_id': str(status_id),
	}
	return datos_categoriaproyecto

def datos_adjunto(data):
	datos_adjunto = {
		'nombre': str(data.get('nombre')),
		'tipo': str(data.get('tipo')),
	}
	return datos_adjunto

def datos_tarea(data):
	datos_tarea = {
		'nombre': str(data.get('nombre')),
		'descripcion': str(data.get('descripcion')),
	}
	return datos_tarea

def datos_subproyecto(data, status_id, categoriaproyecto_id):
	datos_subproyecto = {
		'nombre': str(data.get('nombre')),
		'descripcion': str(data.get('descripcion')),
		'multimediaPath': str(data.get('multimediaPath')),
		'deploylist': str(data.get('deploylist')),
		'status_id': str(status_id),
		'persona_ids': str(data.get('persona_ids')),
		'categoriaproyecto_id': str(categoriaproyecto_id),
		'tarea_ids': str(data.get('tarea_ids')),
		'comentario_ids': str(data.get('comentario_ids')),
		'adjunto_ids': str(data.get('adjunto_ids')),
	}
	return datos_subproyecto

def datos_usuario(data, persona_id, rol_id, status_id):
	datos_usuario = {
		'nombre': str(data.get('nombre')),
		'persona_id': str(persona_id),
		'rol_id': str(rol_id),
		'status_id': str(status_id),
		'email': str(data.get('email')),
		'password': str(data.get('password')),
	}
	return datos_usuario


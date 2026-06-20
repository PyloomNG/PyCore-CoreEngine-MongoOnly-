"""Tests for the domain classes in Collections.py.

Each class mirrors one entity declared in Interfaces/interfaces.py and
produces the BSON-shaped dict that MongoController.insert_one expects.
"""
from Collections import (
    Persona,
    Empresa,
    Subproyecto,
    Productos,
    Servicios,
    Cita,
    Status,
    Usuario,
)


def test_persona_get_document_has_all_keys():
    p = Persona("Ana", "Pérez", "status-1", "/img/ana.png")
    doc = p.get_document()
    assert doc["nombre"] == "Ana"
    assert doc["apellido"] == "Pérez"
    assert doc["status_id"] == "status-1"
    assert doc["multimediaPath"] == "/img/ana.png"


def test_status_get_document_has_creation_date():
    s = Status("Activo", "2026-06-19")
    doc = s.get_document()
    assert doc == {"nombre": "Activo", "fecha_creacion": "2026-06-19"}


def test_producto_get_document_has_precio_and_inventario():
    p = Productos("Crema", "12.50", "30")
    doc = p.get_document()
    assert doc == {"nombre": "Crema", "precio": "12.50", "inventario": "30"}


def test_servicio_get_document_has_precio():
    s = Servicios("Limpieza", "25.00")
    doc = s.get_document()
    assert doc == {"nombre": "Limpieza", "precio": "25.00"}


def test_cita_get_document_includes_foreign_ids():
    c = Cita("Limpieza", "persona-1", "status-1", "t1,t2")
    doc = c.get_document()
    assert doc["nombre"] == "Limpieza"
    assert doc["persona_id"] == "persona-1"
    assert doc["status_id"] == "status-1"
    # tratamiento_ids is stored as a JSON-array-looking string, by design
    assert doc["tratamiento_ids"] == "[t1,t2]"


def test_empresa_get_document_includes_persona_ids_list():
    e = Empresa("ACME", "/img/acme.png", "Description", "p1,p2")
    doc = e.get_document()
    assert doc["nombre"] == "ACME"
    assert doc["persona_ids"] == "[p1,p2]"


def test_subproyecto_get_document_includes_all_lists():
    s = Subproyecto(
        nombre="Sub",
        descripcion="D",
        multimediaPath="/img/x",
        deploylist="a,b",
        status_id="s1",
        persona_ids="p1",
        categoriaproyecto_id="cp1",
        tarea_ids="t1",
        comentario_ids="c1",
        adjunto_ids="a1",
    )
    doc = s.get_document()
    assert doc["nombre"] == "Sub"
    assert doc["persona_ids"] == "[p1]"
    assert doc["tarea_ids"] == "[t1]"
    assert doc["comentario_ids"] == "[c1]"
    assert doc["adjunto_ids"] == "[a1]"


def test_usuario_get_document_includes_credentials():
    u = Usuario(
        "anderson",
        "persona-1",
        "rol-1",
        "status-1",
        "and.are100@outlook.com",
        "hashed-secret",
    )
    doc = u.get_document()
    assert doc["email"] == "and.are100@outlook.com"
    assert doc["password"] == "hashed-secret"
    assert doc["rol_id"] == "rol-1"
    assert doc["status_id"] == "status-1"
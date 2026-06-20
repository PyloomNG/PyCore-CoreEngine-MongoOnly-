"""Tests for the payload factory functions in const.py.

These are pure functions: they take a raw dict (the kind that would come
from ``request.form.to_dict()``) and return a sanitized dict shaped the
way MongoDB wants to store it.
"""
import pytest

from const import (
    datos_persona,
    datos_empresa,
    datos_subproyecto,
    datos_cita,
    datos_productos,
    datos_usuario,
)


def test_datos_persona_stringifies_all_fields():
    payload = {
        "nombre": "Ana",
        "apellido": "Pérez",
        "multimediaPath": "/img/ana.png",
    }
    out = datos_persona(payload, status_id="status-abc")

    assert out == {
        "nombre": "Ana",
        "apellido": "Pérez",
        "status_id": "status-abc",
        "multimediaPath": "/img/ana.png",
    }


def test_datos_persona_handles_missing_keys():
    # All .get(...) calls fall back to None which str() renders as 'None'.
    # This locks in the current behaviour so we notice if it changes.
    out = datos_persona({}, status_id=None)
    assert out["nombre"] == "None"
    assert out["apellido"] == "None"
    assert out["status_id"] == "None"
    assert out["multimediaPath"] == "None"


def test_datos_empresa_includes_persona_ids_string():
    out = datos_empresa(
        {
            "nombre": "ACME",
            "multimediaPath": "/img/logo.png",
            "descripcion": "Test",
            "persona_ids": "id-1,id-2",
        }
    )
    assert out["nombre"] == "ACME"
    assert out["persona_ids"] == "id-1,id-2"


def test_datos_cita_tratamiento_ids_kept_as_string():
    out = datos_cita(
        {"nombre": "Limpieza", "tratamiento_ids": "t1,t2"},
        persona_id="p1",
        status_id="s1",
    )
    assert out["nombre"] == "Limpieza"
    assert out["persona_id"] == "p1"
    assert out["status_id"] == "s1"
    assert out["tratamiento_ids"] == "t1,t2"


def test_datos_productos_all_fields_present():
    out = datos_productos({"nombre": "Crema", "precio": "12.50", "inventario": "30"})
    assert out == {
        "nombre": "Crema",
        "precio": "12.50",
        "inventario": "30",
    }


def test_datos_usuario_keeps_email_and_password_as_strings():
    out = datos_usuario(
        {"nombre": "anderson", "email": "and.are100@outlook.com", "password": "secret"},
        persona_id="p1",
        rol_id="r1",
        status_id="s1",
    )
    assert out["email"] == "and.are100@outlook.com"
    assert out["password"] == "secret"
    assert out["persona_id"] == "p1"
    assert out["rol_id"] == "r1"
    assert out["status_id"] == "s1"


def test_datos_subproyecto_all_lists_kept_as_strings():
    out = datos_subproyecto(
        {
            "nombre": "Sub",
            "descripcion": "D",
            "multimediaPath": "/x",
            "deploylist": "a,b,c",
            "persona_ids": "p1",
            "tarea_ids": "t1",
            "comentario_ids": "c1",
            "adjunto_ids": "a1",
        },
        status_id="s1",
        categoriaproyecto_id="cp1",
    )
    assert out["nombre"] == "Sub"
    assert out["deploylist"] == "a,b,c"
    assert out["persona_ids"] == "p1"
    assert out["tarea_ids"] == "t1"
    assert out["comentario_ids"] == "c1"
    assert out["adjunto_ids"] == "a1"
    assert out["categoriaproyecto_id"] == "cp1"
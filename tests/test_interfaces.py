"""Tests for the declarative schema and the dispatch-table generator.

These guard the single source of truth: ``Interfaces/interfaces.py``.
If an entity is added or its field list changes, this test fails so
the developer remembers to regenerate ``Utils/import_services.py``.
"""
from Interfaces.interfaces import interfaces
from modules.Builders.dictServiceGenerator import generate_services_dict


def test_interfaces_has_expected_core_entities():
    expected = {
        "Persona", "Status", "Rol", "Permisos", "Cita", "Tratamiento",
        "Productos", "Servicios", "Catalogo", "Traducciones", "Label",
        "Empresa", "Comentario", "Categoriaproyecto", "Adjunto",
        "Tarea", "Subproyecto", "Usuario",
    }
    assert set(interfaces.keys()) == expected


def test_interfaces_every_entity_has_at_least_one_field():
    for entity, fields in interfaces.items():
        assert fields, f"Entity {entity!r} declares no fields"
        for f in fields:
            assert isinstance(f, str) and f, f"Entity {entity!r} has a non-string field"


def test_interfaces_every_field_is_a_string():
    for entity, fields in interfaces.items():
        for f in fields:
            assert isinstance(f, str), (
                f"Field {f!r} of {entity!r} is not a string (got {type(f).__name__})"
            )


def test_generate_services_dict_uses_lowercased_service_name():
    services = generate_services_dict()
    assert services["Persona"] == "Service.General.Utils.personaService"
    assert services["Subproyecto"] == "Service.General.Utils.subproyectoService"


def test_generate_services_dict_covers_every_interface_entity():
    services = generate_services_dict()
    assert set(services.keys()) == set(interfaces.keys())


def test_interfaces_multimedia_path_typo_is_fixed():
    """Regression: the schema used to declare 'mutimediaPath' (typo).

    The typo was renamed to 'multimediaPath' across the codebase. This
    test makes sure it stays fixed in the interface declaration.
    """
    for entity, fields in interfaces.items():
        assert "mutimediaPath" not in fields, (
            f"Entity {entity!r} still declares the legacy typo 'mutimediaPath'."
        )
        if "multimediaPath" in fields:
            assert fields.count("multimediaPath") == 1
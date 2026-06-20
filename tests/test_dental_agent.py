"""Tests for the dental agent secret-loading path.

The OpenRouter API key must NEVER be read from source code: it must
come from the environment so it can be rotated and never leaked into
version control.
"""
import importlib
import os

import pytest


def test_dental_agent_raises_if_api_key_missing(monkeypatch):
    """If OPENROUTER_API_KEY is not set, instantiating DentalAgent
    must fail loudly with a clear message rather than silently using an
    empty string (which would produce confusing 401s on the first
    request)."""
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)

    # Force a fresh import in case earlier tests cached the module.
    import Service.Agentes.dental_agent as dental_module

    importlib.reload(dental_module)

    with pytest.raises(RuntimeError, match="OPENROUTER_API_KEY"):
        dental_module.DentalAgent()


def test_dental_agent_model_defaults_when_no_env_override(monkeypatch):
    """When OPENROUTER_MODEL is not set, the documented default model
    must be used."""
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-key-not-real")
    monkeypatch.delenv("OPENROUTER_MODEL", raising=False)

    import Service.Agentes.dental_agent as dental_module

    importlib.reload(dental_module)

    agent = dental_module.DentalAgent()
    assert agent.model == "deepseek/deepseek-chat-v3-0324:free"


def test_dental_agent_model_honours_env_override(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-key-not-real")
    monkeypatch.setenv("OPENROUTER_MODEL", "anthropic/claude-3-haiku")

    import Service.Agentes.dental_agent as dental_module

    importlib.reload(dental_module)

    agent = dental_module.DentalAgent()
    assert agent.model == "anthropic/claude-3-haiku"
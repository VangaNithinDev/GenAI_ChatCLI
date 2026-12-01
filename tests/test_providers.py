import pytest
from openai import OpenAI

from chatcli.providers import get_client, get_model


def test_ollama_provider(monkeypatch):

    monkeypatch.setenv(
        "OLLAMA_BASE_URL",
        "http://localhost:11434/v1"
    )

    client = get_client("ollama")

    assert isinstance(client, OpenAI)


def test_ollama_model(monkeypatch):

    monkeypatch.setenv("OLLAMA_MODEL", "llama3.2:3b")

    assert get_model("ollama") == "llama3.2:3b"


def test_invalid_provider():

    with pytest.raises(ValueError):
        get_client("invalid")


def test_invalid_model_provider():

    with pytest.raises(ValueError):
        get_model("invalid")
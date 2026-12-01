import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_client(provider):
    """Create a client for the selected LLM provider."""

    if provider == "ollama":
        return OpenAI(
            base_url=os.getenv(
                "OLLAMA_BASE_URL",
                "http://localhost:11434/v1"
            ),
            api_key="ollama"
        )

    elif provider == "groq":
        return OpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=os.getenv("GROQ_API_KEY")
        )

    elif provider == "openai":
        return OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    else:
        raise ValueError(
            f"Unsupported provider: {provider}"
        )


def get_model(provider):
    """Return the model configured for the provider."""

    models = {
        "ollama": os.getenv("OLLAMA_MODEL", "llama3.2:3b"),
        "groq": os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        "openai": os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    }

    if provider not in models:
        raise ValueError(f"Unsupported provider: {provider}")

    return models[provider]
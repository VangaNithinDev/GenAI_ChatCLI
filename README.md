# ChatCLI --- Multi-Provider AI Chatbot

ChatCLI is a Python command-line chatbot that connects to local and
cloud-based language models. It supports streaming responses,
conversation history, slash commands, token-usage tracking, and saving
conversations to text files.

## Features

- **Provider connections:** Ollama, Groq, and OpenAI through the
  OpenAI-compatible SDK.
- **Streaming responses:** Display generated text progressively.
- **Conversation memory:** Keep messages in the current chat session.
- **History trimming:** Retain the system prompt and a limited number
  of recent messages.
- **Slash commands:** Manage the chatbot from the terminal.
- **Token usage tracking:** Accumulate input, output, and total token
  counts when the provider reports usage.
- **Conversation saving:** Save chat history as a timestamped `.txt`
  file.
- **Error handling:** Handle common authentication, rate-limit,
  timeout, connection, and API errors.
- **Automated tests:** Test core modules with `pytest`, without making
  live model requests.

> Anthropic's SDK may be installed in the environment, but Anthropic
> provider support is not implemented in the current version.

## Technology Stack

- Python
- OpenAI Python SDK
- Ollama
- Groq API
- python-dotenv
- pytest

## Project Structure

```text
chatcli/
├── chatcli/
│   ├── __init__.py
│   ├── providers.py
│   ├── chat.py
│   ├── history.py
│   ├── usage.py
│   └── storage.py
├── tests/
│   ├── test_history.py
│   ├── test_providers.py
│   ├── test_storage.py
│   └── test_usage.py
├── conversations/          # Created when a conversation is saved
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- `pip`
- Ollama for local model use, or an API key for a supported cloud
  provider

## Setup on Windows

Open Command Prompt or the VS Code terminal and navigate to the project
directory.

Create a virtual environment:

```cmd
python -m venv .venv
```

Activate it:

```cmd
.venv\Scripts\activate
```

Install dependencies:

```cmd
pip install -r requirements.txt
```

If you already have a virtual environment, activate that instead of
creating another one.

## Configuration

Copy `.env.example` to `.env` and add the credentials you intend to use.

Example:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b

OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_MODEL=llama3.2:3b

OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini
```

Keep `.env` private. Do not commit API keys or upload your `.env` file
to GitHub.

## Run with Ollama

Install and start Ollama, then download the model:

```cmd
ollama pull llama3.2:3b
```

The current `main.py` starts ChatCLI with the Ollama provider:

```cmd
python main.py
```

To use Groq or OpenAI, select the corresponding provider in the `chat()`
call in `main.py`, for example:

```python
from chatcli.chat import chat

if __name__ == "__main__":
    chat(provider="groq")
```

For Groq, make sure `GROQ_API_KEY` is configured in `.env`. For OpenAI,
configure `OPENAI_API_KEY`.

## Available Commands

---

Command Description

---

`/help` Show available commands

`/reset` Clear the conversation history
while keeping the system prompt

`/system` Change the system prompt

`/usage` Display accumulated token usage

`/save` Save the current conversation

`/quit` Exit ChatCLI

---

## Run the Tests

From the project root, run:

```cmd
pytest -v
```

The tests cover history trimming, provider configuration, conversation
saving, and usage tracking. They do not require live API calls.

## Notes and Limitations

- Conversation history is held in memory and is not automatically
  restored when the application restarts.
- History trimming is based on message count, not an exact token
  budget.
- Token usage is shown only when the provider returns usage
  information for a request.
- Estimated cloud API costs are not calculated in the current
  implementation.
- The current application entry point defaults to Ollama.

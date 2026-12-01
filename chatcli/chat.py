from chatcli.providers import get_client, get_model
from chatcli.history import trim_history
from chatcli.usage import UsageTracker
from chatcli.storage import save_conversation
from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)

usage_tracker = UsageTracker()

def chat(provider="ollama"):
    client = get_client(provider)
    model = get_model(provider)

    system_prompt = "You are a helpful AI assistant. Give clear and concise answers."

    history = [
        {"role": "system", "content": system_prompt}
    ]

    print("\nChatCLI started")
    print(f"Provider: {provider}")
    print(f"Model: {model}")
    print("Type /help to see available commands.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            # Help command
            if user_input == "/help":
                print("""
Available commands:
  /help    - Show available commands
  /reset   - Clear conversation history
  /system  - Change system prompt
  /quit    - Exit chatbot
""")
                continue

            # Reset command
            if user_input == "/reset":
                history = [
                    {"role": "system", "content": system_prompt}
                ]
                print("Conversation history cleared.\n")
                continue

            # Change system prompt
            if user_input == "/system":
                new_prompt = input("Enter new system prompt: ").strip()

                if new_prompt:
                    system_prompt = new_prompt
                    history[0]["content"] = system_prompt
                    print("System prompt updated.\n")
                else:
                    print("System prompt cannot be empty.\n")

                continue
            #Tokens usage command 
            if user_input == "/usage":
                usage_tracker.display()
                continue

                #Storage command
            if user_input == "/save":
                file_path = save_conversation(history)
                print(f"Conversation saved to: {file_path}\n")
                continue

            # Quit command
            if user_input == "/quit":
                print("Goodbye!")
                break

            history.append({
                "role": "user",
                "content": user_input
            })

            print("AI: ", end="", flush=True)

            history = trim_history(history, max_messages=10)
            stream = client.chat.completions.create(
                model=model,
                messages=history,
                stream=True,
                stream_options={"include_usage": True}
            )

            assistant_reply = ""
            last_usage = None

            for chunk in stream:
                if chunk.usage is not None:
                    last_usage = chunk.usage

                if not chunk.choices:
                    continue

                piece = chunk.choices[0].delta.content or ""

                print(piece, end="", flush=True)
                assistant_reply += piece

            print("\n")

            usage_tracker.add_usage(last_usage)


            history.append({
                "role": "assistant",
                "content": assistant_reply
            })

        except KeyboardInterrupt:
            print("\nChat interrupted. Goodbye!")
            break

        except AuthenticationError:
            print("\nAuthentication failed. Check your API key.\n")

        except RateLimitError:
            print("\nRate limit reached. Please wait and try again.\n")

        except APITimeoutError:
            print("\nRequest timed out. Please try again.\n")

        except APIConnectionError:
            print("\nConnection failed. Check your internet or Ollama server.\n")

        except APIStatusError as error:
            print(f"\nAPI error: {error.status_code}")
            print("Please check the provider response and try again.\n")

        except Exception as error:
            print(f"\nUnexpected error: {error}\n")


if __name__ == "__main__":
    chat()
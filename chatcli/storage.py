from datetime import datetime
from pathlib import Path


def save_conversation(history):
    """Save conversation history to a text file."""

    # Create conversations folder if it doesn't exist
    folder = Path("conversations")
    folder.mkdir(exist_ok=True)

    # Generate a timestamp for the filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    file_path = folder / f"chat_{timestamp}.txt"

    with open(file_path, "w", encoding="utf-8") as file:

        file.write("ChatCLI Conversation\n")
        file.write("=" * 40 + "\n\n")

        for message in history:

            role = message["role"].upper()
            content = message["content"]

            file.write(f"{role}:\n")
            file.write(f"{content}\n\n")

    return file_path
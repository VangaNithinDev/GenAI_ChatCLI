from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("OLLAMA_BASE_URL"),
    api_key="ollama"
)

response = client.chat.completions.create(
    model=os.getenv("OLLAMA_MODEL"),
    messages=[
        {
            "role": "user",
            "content": "Introduce yourself in two sentences."
        }
    ]
)

print(response.choices[0].message.content)
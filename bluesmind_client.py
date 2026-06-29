# Connects to the BluesMinds LLM API.

from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("BLUESMIND_API_KEY"),
    base_url=os.getenv("BLUESMIND_BASE_URL")
)

MODEL = os.getenv("BLUESMIND_MODEL")


def ask_bluesmind(prompt):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
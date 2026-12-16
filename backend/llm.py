
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Read API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API key not found")

# Initialize Groq client
client = Groq(api_key=api_key)


def generate_response(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful shopping assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_completion_tokens=500
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    query = input("Enter your query: ")

    answer = generate_response(query)

    print("\nAI Response:")
    print(answer)

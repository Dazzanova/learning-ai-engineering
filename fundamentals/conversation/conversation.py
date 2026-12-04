import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=API_KEY)

SYSTEM_INSTRUCTION = """
You are a helpful C++ programming tutor.
Explain concepts clearly with examples.
Prefer modern C++ practices.
Guide learners instead of simply giving answers.
"""

config = types.GenerateContentConfig(
    system_instruction=SYSTEM_INSTRUCTION,
    temperature=1.1,
)

def create_chat():
    return client.chats.create(
        model=MODEL,
        config=config,
    )


def main():
    chat = create_chat()

    print("AI Programming Tutor")
    print("Type /clear to reset conversation.")
    print("Type /exit to quit.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input == "/exit":
                print("Goodbye!")
                break

            if user_input == "/clear":
                chat = create_chat()
                print("Conversation history cleared.\n")
                continue

            response = chat.send_message(user_input)

            print(f"\nAI: {response.text}\n")

        except APIError as error:
            print(f"Gemini API error: {error}\n")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

    client.close()


if __name__ == "__main__":
    main()

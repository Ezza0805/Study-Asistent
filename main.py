import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=API_KEY)

SYSTEM_INSTRUCTION = """
You are a helpful study assistant for a college student.
Explain concepts clearly and provide practical examples.
Use Indonesian unless the user requests another language.
"""

def ask_llm(prompt):
    try:
        response = client.models.generate_content(
            model = "gemini-3.5-flash-lite",
            contents = f"""
            {SYSTEM_INSTRUCTION}

            Student question:
            {prompt}
            """
        )
        return response.text

    except Exception as e:
        return f"An error occurred while contacting the AI: {e}"

def main():
    print("=" * 30)
    print("Cli Study Assistant")
    print("=" * 30)

    while True:
        question = input("you: ").strip()
        if question.lower() == "quit":
            print("Thanks for using Study Assistant: Good Bye\n")
            break

        if not question:
            print("Please insert some question first.\n")
            continue

        print("\nStudy Assistant: \n")
        answer = ask_llm(question)
        print(answer)
        print()

if __name__ == "__main__":
    main()
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

from conversation import Conversation
from prompts import SYSTEM_INSTRUCTION, explain_concept, quiz_me

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=API_KEY)

def ask_llm(messages):
    try:
        Contents = []

        for message in messages:
            if message["role"] == "system":
                continue

            role = message["role"]

            if role == "assistant":
                role = "model"

            Contents.append(
                types.Content(
                    role=role,
                    parts=[
                        types.Part.from_text(text=message["content"])
                    ]
                )
            )

        response = client.models.generate_content(
            model = "gemini-3.5-flash-lite",
            contents = Contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION
            )
        )
        return response.text

    except Exception as e:
        return f"An error occurred while contacting the AI: {e}"

def main():
    print("=" * 30)
    print("Cli Study Assistant")
    print("=" * 30)
    conversation = Conversation()

    while True:
        question = input("you: ").strip()
        if question.lower() == "quit":
            print("Thanks for using Study Assistant: Good Bye\n")
            break

        if not question:
            print("Please insert some question first.\n")
            continue

        if question == "/save":
            conversation.save()
            print("Conversation saved successfully.\n")
            continue

        if question == "/load":
            conversation.load()
            print("Conversation loaded.\n")
            continue

        if question == "/quiz":
            print("Usage: /quiz <topic> <number_of_questions>")
            continue

        if question == "/explain":
            print("Usage: /explain <topic>")
            continue

        if question.startswith("/explain "):
            topic = question[len("/explain "):].strip()

            if not topic:
                print("Please provide a topic.")
                continue

            prompt = explain_concept(topic)

        elif question.startswith("/quiz "):
            command_args = question[len("/quiz "):].strip()

            try:
                topic, num_questions = command_args.rsplit(maxsplit=1)
                num_questions = int(num_questions)

                if num_questions <= 0:
                    print("Number of questions must be greater than zero.")
                    continue

                prompt = quiz_me(topic, num_questions)

            except ValueError:
                print("Usage: /quiz <topic> <number_of_questions>")
                continue

        else:
            prompt = question

        # Save user message
        conversation.add_message("user", prompt)

        # Send conversation history to Gemini
        answer = ask_llm(conversation.messages)

        # Save assistant response
        conversation.add_message("assistant", answer)

        # Display assistant response
        print("\nStudy Assistant:")
        print(answer)
        print()

if __name__ == "__main__":
    main()
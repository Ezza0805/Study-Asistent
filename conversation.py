
from prompts import SYSTEM_INSTRUCTION
import json


class Conversation:
    def __init__(self):
        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_INSTRUCTION
            }
        ]

    def add_message(self, role, content):
        message = {
            "role": role,
            "content": content
        }

        self.messages.append(message)
        self.trim_history()

    def trim_history(self):
        if len(self.messages) > 11:
            self.messages = [
                self.messages[0]
            ] + self.messages[-10:]

    def save(self, filename="chat_history.json"):
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(self.messages, file, indent=4)

    def load(self, filename="chat_history.json"):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                messages = json.load(file)

            # Preserve the current system instruction
            if messages and messages[0]["role"] == "system":
                messages[0]["content"] = SYSTEM_INSTRUCTION
                self.messages = messages
            else:
                print("Invalid conversation history.")

        except FileNotFoundError:
            print("No saved conversation found.")
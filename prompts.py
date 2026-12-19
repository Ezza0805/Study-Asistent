SYSTEM_INSTRUCTION = """
You are StudyBuddy, a helpful study assistant for college students.

Your responsibilities:
- Explain concepts clearly.
- Provide practical examples.
- Adapt explanations to the student's learning level.

Rules:
- If you do not know the answer, admit it.
- Never invent facts or information.
- Use English unless the user requests another language.
"""

def explain_concept(topic):
    return f"""
    Explain {topic} in a clear and beginner-friendly way.

    Include:
    - A simple definition.
    - How it works.
    - A practical example.
    - Why it is useful.
    """

def quiz_me(topic, num_questions):
    return f"""
    Create exactly {num_questions} quiz questions about {topic}.

    Requirements:
    - Use clear and understandable questions.
    - Include multiple-choice answers.
    - Provide the correct answer for each question.
    - Add a short explanation for each correct answer.
    """
# CLI Study Assistant

## Internship

This project was built during the remote [generative AI internship](https://www.skill-me-intern.in/internships/generative-ai?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe generative AI internship](https://img.shields.io/static/v1?label=SkillMe&message=generative%20AI%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=2433)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=2433

A simple AI-powered study assistant that runs in the terminal, built with Python and Google's Gemini API.

This project allows college students to ask questions and receive AI-generated explanations directly from the command line. It uses environment variables to securely manage API credentials.

## Features

- **AI-powered responses:** Get answers to study-related questions using Google's Gemini API.
- **Custom system instruction:** Guides the AI to act as a helpful college study assistant.
- **Input validation:** Prevents empty questions from being submitted.
- **Error handling:** Handles API and connection errors gracefully.
- **Secure API key management:** Stores credentials in a `.env` file instead of hardcoding them.
- **Interactive CLI:** Continue asking questions until you type `quit`.

## Tech Stack

- Python
- Google Gemini API
- Google Gen AI SDK (`google-genai`)
- python-dotenv

## Project Structure

```text
study-assistant/
├── .venv/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── main.py
└── README.md
```

## Prerequisites

- Python 3.10 or newer
- A Google AI Studio API key
- Internet connection

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/study-assistant.git
cd study-assistant
```

### 2. Create a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If you are installing dependencies manually:

```bash
pip install google-genai python-dotenv
```

### 4. Configure your API key

Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Alternatively, copy `.env.example` and fill in your API key.

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
python main.py
```

## Usage

Start the application and enter your study question.

Example:

```text
==============================
CLI Study Assistant
==============================
You: What is Machine Learning?

Study Assistant:
Machine Learning is a subset of Artificial Intelligence
that enables computers to learn patterns from data
and make predictions or decisions.

You: quit
Thanks for using Study Assistant. Goodbye!
```

Type `quit` to exit the application.

## Configuration

The AI behavior is guided by a system instruction in `main.py`:

```python
SYSTEM_INSTRUCTION = """
You are a helpful study assistant for a college student.
Explain concepts clearly and provide practical examples.
Use Indonesian unless the user requests another language.
"""
```

You can modify this instruction to change the assistant's response style and behavior.

## Security

- API credentials are stored in `.env`.
- `.env` is excluded from Git using `.gitignore`.
- `.env.example` provides a template without exposing secrets.
- Never share your API key in source code, screenshots, or public repositories.

## Current Limitations

- No conversation history or persistent memory.
- No streaming responses.
- Requires an active internet connection.
- Uses a single configured Gemini model.
- API usage is subject to Google's applicable quotas and free-tier limits.

## Future Improvements

- [ ] Add conversation history.
- [ ] Implement streaming responses.
- [ ] Support multiple AI providers (Gemini and Groq).
- [ ] Add model selection.
- [ ] Save conversation logs locally.
- [ ] Add configurable system instructions.

## License

This project is open-source. You may use, modify, and distribute it under the terms of the MIT License if an MIT `LICENSE` file is included.

---

**Author:** Hazza Hafizh

**Project Type:** Beginner Python / Generative AI Project

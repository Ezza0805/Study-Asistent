# StudyBuddy – CLI AI Study Assistant

An AI-powered study assistant built with Python and Google's Gemini API. StudyBuddy helps college students understand concepts, generate quizzes, and maintain conversation context through an interactive command-line interface.

## Internship

This project was built during the remote [Generative AI Internship](https://www.skill-me-intern.in/internships/generative-ai?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/).

Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe Generative AI Internship](https://img.shields.io/static/v1?label=SkillMe&message=generative%20AI%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=2433)

**Verified Proof of Work:**  
https://www.skill-me-intern.in/portfolio.html?student_id=2433

## Features

- **AI-powered responses:** Generate study-related explanations using Google's Gemini API.
- **Custom system instructions:** Define StudyBuddy's behavior and response guidelines through a dedicated prompt configuration.
- **Conversation memory:** Maintain context across multiple messages during a session.
- **Conversation history management:** Automatically limit conversation history to the latest 10 messages while preserving the system instruction.
- **Concept explanations:** Use `/explain` to generate structured explanations of specific topics.
- **Quiz generation:** Use `/quiz` to generate a configurable number of questions about a topic.
- **Persistent conversation storage:** Save and restore conversation history using JSON files.
- **Retry mechanism:** Automatically retry temporary API failures, including server overload and rate-limit errors.
- **Input validation:** Prevent empty or incomplete commands from being processed.
- **Secure API key management:** Store API credentials in environment variables using `.env`.
- **Interactive CLI:** Interact with StudyBuddy directly through the terminal.

## Tech Stack

- Python
- Google Gen AI SDK (`google-genai`)
- Gemini API
- JSON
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
├── conversation.py
├── prompts.py
└── chat_history.json
```

> Note: `.venv/`, `.env`, and generated conversation history files should not be committed to the public repository unless intentionally shared.

## Prerequisites

- Python 3.10 or newer
- Google AI Studio API key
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

Alternatively:

```bash
pip install google-genai python-dotenv
```

### 4. Configure your API key

Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Alternatively, copy `.env.example` and provide your API key.

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
python main.py
```

## Usage

StudyBuddy supports regular conversations and dedicated study commands.

### Regular Conversation

Ask questions naturally:

```text
You: What is Machine Learning?

StudyBuddy:
Machine Learning is a subset of Artificial Intelligence
that enables computers to learn patterns from data...
```

StudyBuddy maintains conversation context, allowing follow-up questions:

```text
You: Can you give me a practical example?

StudyBuddy:
A practical example of Machine Learning is an email
spam detection system...
```

### Explain Command

Use `/explain` followed by a topic:

```text
You: /explain Artificial Intelligence
```

StudyBuddy generates a structured explanation containing:

- A simple definition.
- How the concept works.
- A practical example.
- Why the concept is useful.

### Quiz Command

Use `/quiz` followed by a topic and the number of questions:

```text
You: /quiz Python Programming 5
```

StudyBuddy generates five quiz questions with multiple-choice answers, correct answers, and explanations.

### Save Conversation

Save the current conversation history:

```text
You: /save
```

The conversation is stored locally in `chat_history.json`.

### Load Conversation

Restore a previously saved conversation:

```text
You: /load
```

This allows StudyBuddy to continue using the restored conversation context.

### Exit Application

```text
You: quit
```

## Architecture

StudyBuddy separates its responsibilities into three main Python modules:

| File | Responsibility |
|---|---|
| `main.py` | Application entry point, Gemini API integration, and CLI command handling. |
| `conversation.py` | Conversation management, history trimming, and JSON persistence. |
| `prompts.py` | System instructions and reusable prompt templates. |

### Conversation Management

The `Conversation` class manages messages using a role-based structure:

```python
{
    "role": "user",
    "content": "What is Artificial Intelligence?"
}
```

Supported roles include:

- `system`
- `user`
- `assistant`

The conversation history is automatically trimmed to retain the latest 10 conversational messages while preserving the system instruction.

### Error Handling and Retry Mechanism

StudyBuddy implements a retry mechanism for temporary API failures.

It supports retries for common temporary errors, including:

- HTTP 429 – Too Many Requests.
- HTTP 500 – Internal Server Error.
- HTTP 502 – Bad Gateway.
- HTTP 503 – Service Unavailable.
- HTTP 504 – Gateway Timeout.

The retry mechanism uses exponential backoff to provide increasing waiting periods between attempts.

Failed API responses are not stored as valid assistant messages.

## Security

- API credentials are stored in `.env`.
- `.env` is excluded from Git using `.gitignore`.
- `.env.example` provides a configuration template without exposing secrets.
- Conversation history is stored locally.
- Never expose API keys in source code, screenshots, or public repositories.

## Current Limitations

- Requires an active internet connection.
- API availability depends on the selected model and provider.
- API requests are subject to applicable quotas and rate limits.
- Conversation history is stored locally rather than in a database.
- No streaming responses yet.
- Only one configured AI provider is currently supported.

## Future Improvements

- [ ] Implement streaming responses.
- [ ] Support multiple AI providers, such as Gemini and Groq.
- [ ] Add interactive model selection.
- [ ] Add configurable generation parameters.
- [ ] Implement automated testing.
- [ ] Improve conversation history validation and management.

## License

This project is open-source. You may use, modify, and distribute it under the terms of the MIT License if an MIT `LICENSE` file is included.

---

**Author:** Hazza Hafizh

**Project Type:** Python / Generative AI / CLI Application

**Internship:** SkillMe – Generative AI Internship
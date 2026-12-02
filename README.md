# Terminal AI Chatbot

A lightweight, interactive AI chatbot built with Python and the Groq API. It allows users to communicate with a Large Language Model directly from their terminal.

The application uses Docker to provide a consistent and reproducible execution environment, making it easy to build, run, and distribute.

## Overview

This project demonstrates how to integrate a Large Language Model (LLM) into a Python application using an external API.

Users can interact with the chatbot through a command-line interface (CLI). The application maintains conversation history during the session, allowing the model to use previous messages as context when generating responses.

The project is containerized with Docker to simplify deployment and eliminate the need for users to manually install Python dependencies.

## Features

- Interactive terminal-based chatbot.
- Integration with an LLM through the Groq API.
- Context-aware conversations using message history.
- Environment variable management for API credentials.
- Dockerized application for consistent execution.
- Lightweight implementation without AI frameworks such as LangChain.

## Technology Stack

| Technology      | Purpose                         |
| --------------- | ------------------------------- |
| Python          | Application logic               |
| Groq API        | LLM inference                   |
| Groq Python SDK | API communication               |
| python-dotenv   | Environment variable management |
| Docker          | Application containerization    |

## Architecture

The application follows a simple request-response workflow:

1. The user enters a message in the terminal.
2. Python receives the input.
3. The message is added to the conversation history.
4. The application sends the conversation to the Groq API.
5. The LLM generates a response.
6. Python displays the response in the terminal.
7. The conversation history is updated.

## Project Structure

```text
terminal-chatbot/
├── chatbot.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── .env
└── README.md
```

> The `.env` file is created locally and is not included in version control.

## Getting Started

### Prerequisites

Before running the application, make sure you have:

- Docker Desktop or Docker Engine installed.
- A Groq API key.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/terminal-chatbot.git
cd terminal-chatbot
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/keys

**Security:** Never commit your API key or share it publicly.

### 3. Build the Docker image

```bash
docker build -t terminal-chatbot:1.0 .
```

### 4. Run the application

```bash
docker run -it --rm --env-file .env terminal-chatbot:1.0
```

### 5. Start chatting

Enter your questions directly into the terminal.

Type `exit` to terminate the conversation.

## Running Without Docker

You can also run the application locally using Python.

Create and activate a virtual environment:

```bash
python -m venv venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your `.env` file and configure your API key, then execute:

```bash
python chatbot.py
```

## Docker Configuration

The project uses a lightweight Python base image:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY chatbot.py .

CMD ["python", "chatbot.py"]
```

The API key is passed at container runtime using `--env-file`, rather than being embedded in the Docker image.

## Limitations

- Requires an internet connection to communicate with the LLM API.
- Requires a valid Groq API key.
- API usage is subject to the provider's rate limits and availability.
- Conversation history is maintained in memory and is lost when the application exits.
- No persistent conversation storage or graphical user interface.

## Future Improvements

- Add streaming responses.
- Implement conversation history management.
- Add configurable system prompts.
- Support multiple LLM providers.
- Add automated tests.
- Introduce a web interface using FastAPI.

## Learning Objectives

This project was developed to practice:

- Integrating external LLM APIs into Python applications.
- Understanding request-response communication with AI models.
- Managing environment variables and API credentials.
- Building and running Docker images and containers.
- Understanding the fundamentals of application containerization.

## License

This project is open-source and available under the MIT License.

---

**Author:** Ahmed Melliti

**GitHub:** https://github.com/AhmedMelliti9

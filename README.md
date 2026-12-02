
# Terminal AI Chatbot

A simple AI chatbot built with Python and the Groq API.
The application runs in the terminal and is containerized using Docker.

## Technologies
- Python
- Groq API
- Docker

## Requirements
- Docker Desktop or Docker Engine
- A Groq API key

## Setup

Clone the repository:

    git clone YOUR_GITHUB_REPOSITORY_URL

Navigate to the project:

    cd terminal-chatbot

Create a .env file:

    GROQ_API_KEY=your_api_key_here

Build the Docker image:

    docker build -t terminal-chatbot:1.0 .

Run the chatbot:

    docker run -it --rm --env-file .env terminal-chatbot:1.0

Type exit to quit.

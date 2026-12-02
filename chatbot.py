
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

# Initialize Groq client
client = Groq(api_key=api_key)

# Store conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. Give clear and simple answers."
    }
]

print("=" * 45)
print("       MY TERMINAL AI CHATBOT")
print("=" * 45)
print("Type 'exit' to quit.\n")

while True:

    # Get user input
    user_input = input("You: ").strip()

    if not user_input:
        continue

    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    # Add user message to conversation
    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        # Send conversation to the LLM
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            max_completion_tokens=1000
        )

        # Extract AI response
        bot_response = response.choices[0].message.content

        # Display response
        print(f"\nBot: {bot_response}\n")

        # Save AI response to conversation history
        messages.append({
            "role": "assistant",
            "content": bot_response
        })

    except Exception as error:
        print(f"\nError: {error}\n")

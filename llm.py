
import os

from dotenv import load_dotenv
from groq import Groq
from memory import (
    initialize_database,
    load_recent_messages,
    save_turn
)

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")

if not api_key or not model:
    raise ValueError("Missing API key or model configuration")

client = Groq(api_key=api_key)
initialize_database()
MAX_HISTORY_TURNS = 3

# Short-term conversation memory
conversation_history = [
    {
        "role": "system",
        "content": (
            "You are EvoMind AI, an intelligent AI assistant. "
            "Provide accurate, relevant and concise responses."
        )
    }
] + load_recent_messages(MAX_HISTORY_TURNS * 2)

def trim_memory():
    global conversation_history

    system_message = conversation_history[:1]

    max_messages = MAX_HISTORY_TURNS * 2

    recent_messages = conversation_history[1:][-max_messages:]

    conversation_history = system_message + recent_messages


def generate_response(prompt):

    # Store the user's message
    conversation_history.append({
        "role": "user",
        "content": prompt
    })


    try:
        # Send the entire conversation to the LLM
        response = client.chat.completions.create(
            model=model,
            messages=conversation_history
        )

        # Extract the AI response
        answer = response.choices[0].message.content
        save_turn(prompt, answer)
        usage = response.usage

        if usage is not None:
            print("\n--- Token Usage ---")
            print(f"Input tokens: {usage.prompt_tokens}")
            print(f"Output tokens: {usage.completion_tokens}")
            print(f"Total tokens: {usage.total_tokens}")
            print("-------------------")

        # Store the AI response
        conversation_history.append({
            "role": "assistant",
            "content": answer
        })
        trim_memory()

        print(f"Memory size: {len(conversation_history)} messages")
        return answer

    except Exception:
        # Remove the last user message if the API fails
        conversation_history.pop()
        raise

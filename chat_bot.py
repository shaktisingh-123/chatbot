import os
from openai import OpenAI

# Set your API key as an environment variable (recommended) 
# or replace os.getenv("OPENAI_API_KEY") with your actual key string.
api_key = os.getenv("OPENAI_API_KEY") 
client = OpenAI(api_key="AIzaSyCwcRlB1KMnvMDESGLfEHaeNzVtNaobS4k")

MODEL = "gpt-3.5-turbo" # You can use other models like gpt-4o-mini
SYSTEM_PROMPT = "You are a helpful and friendly assistant."
messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print(f"Chatbot: Hi! I am an AI assistant. Type 'exit' to quit.")

def get_ai_response(user_input):
    """Adds user input to history and gets AI response."""
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.7 # Controls randomness (0.0 to 1.0)
    )
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    return reply

while True:
    user_input = input("You: ")
    if user_input.strip().lower() in {"exit", "quit", "bye"}:
        print("Chatbot: Goodbye!")
        break
    
    if not api_key:
        print("Error: OPENAI_API_KEY is not set. Please set the environment variable.")
        break
        
    answer = get_ai_response(user_input)
    print("Chatbot:", answer)
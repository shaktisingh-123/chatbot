print("Chatbot: Hi! I am a simple rule-based chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    user_input_lower = user_input.lower()

    if user_input_lower in ["hello", "hi", "hey"]:
        print("Chatbot: Hello there! How can I help you today?")
    elif "how are you" in user_input_lower:
        print("Chatbot: I'm just a program, but I'm doing well! Thank you for asking.")
    elif user_input_lower in ["bye", "quit", "exit"]:
        print("Chatbot: Goodbye! Have a great day.")
        break
    else:
        print("Chatbot: Sorry, I didn't understand that. Can you rephrase?")

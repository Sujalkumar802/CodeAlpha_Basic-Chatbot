print("🤖 Smart Chatbot Started!")
print("Type 'bye' to exit.\n")

while True:

    user = input("You: ").lower()

    # Greetings
    if "hello" in user or "hi" in user:
        print("Chatbot: Hello! 😊")

    elif "how are you" in user:
        print("Chatbot: I am fine, thanks!")

    elif "your name" in user:
        print("Chatbot: My name is Smart Chatbot.")

    elif "who are you" in user:
        print("Chatbot: I am a Python chatbot.")

    elif "python" in user:
        print("Chatbot: Python is a programming language.")

    elif "ai" in user:
        print("Chatbot: AI means Artificial Intelligence.")

    elif "joke" in user:
        print("Chatbot: Why did the computer sleep? Because it was tired of processing!")

    elif "study" in user or "exam" in user:
        print("Chatbot: Study hard and do your best!")

    elif "girl" in user:
       print("Chatbot: I am just a virtual chatbot.")

    elif "boy" in user:
       print("Chatbot: I am neither a boy nor a girl.")

    elif "love" in user:
       print("Chatbot: Love is a beautiful feeling.")

    elif "friend" in user:
       print("Chatbot: Yes, we are friends!")

    elif "thank" in user:
       print("Chatbot: You're welcome!")

    elif "bye" in user:
        print("Chatbot: Goodbye! 👋")
        break

    else:
        print("Chatbot: Interesting! Tell me more.")
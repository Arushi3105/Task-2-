# Rule-Based Chatbot

def chatbot():
    print("🤖 ===== Welcome to the ChatBot ===== 🤖")
    print("💬 You can chat with me.")
    print("😊 Type 'bye' anytime to exit.\n")

    while True:
        user = input("🧑 You: ").lower()

        if user == "hello":
            print("🤖 ChatBot: Hi! 😊👋")

        elif user == "how are you":
            print("🤖 ChatBot: I'm fine, thanks! 😄")

        elif user == "what can you do":
            print("🤖 ChatBot: I can answer simple questions and chat with you! 💬")

        elif user == "tell me a joke":
            print("🤖 ChatBot: Why did the computer go to the doctor? 💻 Because it caught a virus! 😂")

        elif user == "thank you":
            print("🤖 ChatBot: You're welcome! 😊💖")

        elif user == "good morning":
            print("🤖 ChatBot: Good Morning! 🌞 Have a wonderful day!")

        elif user == "good night":
            print("🤖 ChatBot: Good Night! 🌙 Sweet dreams! 😴")

        elif user == "bye":
            print("🤖 ChatBot: Goodbye! 👋😊 Have a great day! 🌸")
            break

        else:
            print("🤖 ChatBot: 🤔 Sorry, I don't understand that. Please try something else!")

# Run the chatbot
chatbot()
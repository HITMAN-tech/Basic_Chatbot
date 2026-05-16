def get_reply(user_message):
    message = user_message.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return "Hi! How can I help you?"
    elif message == "how are you":
        return "I'm fine, thanks! How are you?"
    elif message in ["what is your name", "your name"]:
        return "My name is CodeAlpha Bot."
    elif message in ["what can you do", "help"]:
        return "I can reply to simple messages like hello, how are you, name, help, and bye."
    elif message in ["bye", "exit", "quit"]:
        return "Goodbye!"
    else:
        return "Sorry, I do not understand that. Type 'help' to see examples."


def run_chatbot():
    print("Welcome to Basic Chatbot!")
    print("Type 'bye' to exit.\n")

    while True:
        user_message = input("You: ")
        reply = get_reply(user_message)
        print("Bot:", reply)

        if user_message.lower().strip() in ["bye", "exit", "quit"]:
            break


if __name__ == "__main__":
    run_chatbot()


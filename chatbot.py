
def chatbot():
    print("===== MY CHATBOT =====")
    print("Hello! I am a simple chatbot.")
    print("Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hello! How are you?")

        elif user == "how are you":
            print("Bot: I am fine. Thank you!")

        elif user == "what is your name":
            print("Bot: I am CodeAlpha Chatbot.")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()

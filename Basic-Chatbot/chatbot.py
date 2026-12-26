
print("Welcome to My Chatbot!")
print("-----------------------")
print("You can ask me simple questions.")
print("Type 'bye' to stop chatting.")

while True:
    user = input("\nYou: ").lower().strip()

    if user == "hello" or user == "hi":
        print("Bot: Hello! Nice to meet you.")

    elif "your name" in user:
        print("Bot: My name is Python Chatbot.")

    elif "how are you" in user:
        print("Bot: I am fine. How are you?")

    elif "who created you" in user:
        print("Bot: I was created using Python.")

    elif "what can you do" in user:
        print("Bot: I can answer some basic questions.")

    elif "good morning" in user:
        print("Bot: Good morning! Have a nice day.")

    elif "good evening" in user:
        print("Bot: Good evening! How was your day?")

    elif "what is python" in user:
        print("Bot: Python is a popular programming language.")

    elif "where are you from" in user:
        print("Bot: I am a chatbot created using Python.")

    elif "thank" in user:
        print("Bot: You are welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand.")




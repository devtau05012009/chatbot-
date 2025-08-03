def chatbot():
    print("chatbot: Hello! I am a chatbot. Type 'bye' to exit.")
    while True:
        user_input = input("you: ").lower()

        if user_input in ["hi", "hello"]:
            print("chatbot: Hello! How can I help you?")
        elif user_input in ["how are you", "how are you doing"]:
            print("chatbot: I'm a program, but I'm doing great! How about you?")
        elif user_input in ["bye", "exit", "quit"]:
            print("chatbot: Goodbye! Have a great day!")
            break
        elif "your name" in user_input:
            print("chatbot: I'm your friendly  chatbot.")
        elif "help" in user_input:
            print("chatbot: I am here to help you.")
        else:
            print("chatbot: I'm not sure I understand.")

# Call the function to run the chatbot
chatbot()


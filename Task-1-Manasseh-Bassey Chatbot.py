def chatbot():
    print("Chatbot: Hello! I am a simple rule-based chatbot. How can I help you today?")
    print("Chatbot: (Type 'exit' or 'quit' to end the conversation)")

    # 3. Run in a continuous loop
    while True:
        # Get user input and convert to lowercase for easier matching
        user_input = input("You: ").strip().lower()

        # 1. Handle exit commands
        if user_input in ['exit', 'quit', 'bye', 'goodbye']:
            print("Chatbot: Goodbye! Have a great day!")
            break  # This breaks the continuous loop and ends the program
        
        # 1 & 2. Handle greetings using if-else logic
        elif user_input in ['hello', 'hi', 'hey', 'greetings']:
            print("Chatbot: Hi there! How are you doing?")
            
        # 2. Use if-else logic for other predefined responses
        elif "how are you" in user_input:
            print("Chatbot: I'm just a computer program, but I'm doing well! Thanks for asking.")
            
        elif "your name" in user_input:
            print("Chatbot: I am a simple rule-based chatbot created for your internship task.")
            
        elif "help" in user_input:
            print("Chatbot: I can respond to simple greetings. Try saying 'hello' or asking 'how are you'.")
            
        # Default response for unrecognized inputs
        else:
            print("Chatbot: I'm sorry, I don't understand that. Try saying 'hi' or 'help'.")

if __name__ == "__main__":
    # This starts the chatbot when you run the file
    chatbot()

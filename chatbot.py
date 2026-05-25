# Simple AI Chatbot in Python

def chatbot():

    print("===== SMART CHATBOT =====")
    print("Type 'exit' to close the chatbot.\n")

    while True:

        # User input
        user = input("You: ").lower()

        # Exit condition
        if user == "exit":
            print("Bot: Goodbye! Have a nice day.")
            break

        # Greetings
        elif "hello" in user or "hi" in user:
            print("Bot: Hello! How can I help you?")

        elif "how are you" in user:
            print("Bot: I am fine. Thanks for asking!")

        elif "your name" in user:
            print("Bot: I am a Python Chatbot.")

        elif "who made you" in user:
            print("Bot: I was created using Python programming.")

        # Time and date
        elif "time" in user:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print("Bot: Current time is", current_time)

        elif "date" in user:
            from datetime import datetime
            current_date = datetime.now().strftime("%d-%m-%Y")
            print("Bot: Today's date is", current_date)

        # Basic questions
        elif "python" in user:
            print("Bot: Python is a popular programming language.")

        elif "java" in user:
            print("Bot: Java is widely used for backend and enterprise applications.")

        elif "html" in user:
            print("Bot: HTML is used to create web pages.")

        elif "css" in user:
            print("Bot: CSS is used for styling web pages.")

        elif "weather" in user:
            print("Bot: Please check a weather website or app for live updates.")

        elif "bye" in user:
            print("Bot: Goodbye!")
            break

        # Default response
        else:
            print("Bot: Sorry, I don't understand that question.")

# Run chatbot
chatbot()
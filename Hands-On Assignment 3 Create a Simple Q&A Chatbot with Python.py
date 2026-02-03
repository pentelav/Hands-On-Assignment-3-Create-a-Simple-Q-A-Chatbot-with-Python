# The required libraries were brought in to develop a chatbot using ChatterBot library.
# The chatbot was started and trained with various corpora to respond to both general and greetings, as well as specific dialogues.
# The chatbot was programmed to communicate with the users in an endless circle, and will respond to the user until the user enters the word exit to terminate the dialogue.
# Keyboard interrupts were taken care of to leave in an elegant way.

# Importing necessary libraries for creating a chatbot
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Initializing the chatbot with a specific name and storage adapter
chatbot = ChatBot('Data Bot', storage_adapter='chatterbot.storage.SQLStorageAdapter')

# Creating a new trainer for the chatbot
trainer = ChatterBotCorpusTrainer(chatbot)

# Training the chatbot using the English corpus to understand general English conversations
trainer.train("chatterbot.corpus.english")

# Training the chatbot using the greetings corpus to handle common greetings
trainer.train("chatterbot.corpus.english.greetings")

# Training the chatbot using the conversations corpus to improve conversation skills
trainer.train("chatterbot.corpus.english.conversations")

# Defining the main function to interact with the chatbot
def chat():
    # Displaying the bot's greeting message
    print("Bot: Hello! How can I assist you today?")

    # Creating a loop for continuous user interaction with the chatbot
    while True:
        try:
            # Getting the user's input for the chatbot to respond to
            user_input = input("User: ")

            # Breaking the loop if the user types exit
            if user_input.lower() == 'exit':
                print("Bot: Goodbye! Take care.")
                break

            # Getting the chatbot's response based on the user's input
            response = chatbot.get_response(user_input)

            # Displaying the chatbot's response
            print(f"Bot: {response}")

        # Handling interruptions and ending the conversation gracefully
        except KeyboardInterrupt:
            print("\nBot: Goodbye! Take care.")
            break

# Starting the chatbot interaction
if __name__ == "__main__":
    chat()

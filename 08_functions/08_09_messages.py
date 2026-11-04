'''

Raymond Nault
Chapter 8: Functions

'''

# function to display messages

def show_messages(messages):
    for message in messages:
        print(message)

messages = ["Hello, world!", "What's up?", "How are you?", "Goodbye!"]
show_messages(messages)
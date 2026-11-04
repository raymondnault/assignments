'''

Raymond Nault
Chapter 8: Functions

'''

# function to display messages, then will send messages

def show_messages(messages):
    for message in messages:
        print(message)

messages = ['Hello, world!', "What's up?", 'How are you?', 'Goodbye!']
show_messages(messages)

def send_messages(messages):
    sent_messages =[]
    while messages:
        current_message = messages.pop(0)
        print(f"Sending message: {current_message}")
        sent_messages.append(current_message)
    return sent_messages

sent_messages = send_messages(messages)
print("Sent messages:", sent_messages)

# function to archive messages
def archive_messages(sent_messages):
    archived_messages = []
    while sent_messages:
        archived_messages.append(sent_messages.pop(0))
    return archived_messages

archived_messages = archive_messages(sent_messages)
print("Archived messages:", archived_messages)
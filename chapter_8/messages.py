# Make a list of short text messages and pass it to the function to display.
messages = ["Hi", "Hello", "Thankyou", "Welcome"]

def show_messages(messages):
    """Display short messages from a list."""
    for message in messages:
        print(message)

show_messages(messages)

# Transfer short messages from one list to another.
sent_messages = []

def send_messages(messages):
    """Transfer message from one list to another."""
    while messages:
        message = messages.pop()
        print(message)
        sent_messages.append(message)

send_messages(messages)
print(f"messages: {messages}")
print(f"sent_messages: {sent_messages}")

# Sending the function a copy of the list.
def send_messages(messages):
    """Transfer message from one list to another."""
    while messages:
        message = messages.pop()
        print(message)
        sent_messages.append(message)

send_messages(messages[:])
print(f"messages: {messages}")
print(f"sent_messages: {sent_messages}")
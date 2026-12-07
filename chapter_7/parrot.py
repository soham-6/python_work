# Using the input() function to repeat what the user enters.
message = input("Tell me something, I will repeat it back to you: ")
print(message)

# Using while loop to keep repeating the input() until user quits.
prompt = "\nTell me something, I will repeat it back to you."
prompt += "\nEnter 'quit' to end the program. "

message = ""
while message != "quit":
    message = input(prompt)
    if message != "quit":
        print(message)

# Using a flag to quit the loop.
prompt = "\nTell me something, I will repeat it back to you."
prompt += "\nEnter 'quit' to end the program. "

active = True
while active:
    message = input(prompt)
    if message == "quit":
        active = False
    else:
        print(message)
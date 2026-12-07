# Use while loop to prompt the user to enter pizza toppings until they enter quit.
prompt = "\nPlease enter your pizza toppings."
prompt += "\nEnter 'quit' to exit: "

message = ""

while message != "quit":
    message = input(prompt)

    if message != "quit":
        print(f"Added {message} to your pizza.")   
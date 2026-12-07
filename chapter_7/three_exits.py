# Use while loop to prompt the user to enter pizza toppings until they enter quit then exit using 3 different ways.

# Using conditional test.
prompt = "\nPlease enter your pizza toppings."
prompt += "\nEnter 'quit' to exit: "

message = ""

while message != "quit":
    message = input(prompt)

    if message != "quit":
        print(f"Added {message} to your pizza.")   

# Using an active variable.
prompt = "\nPlease enter your pizza toppings."
prompt += "\nEnter 'quit' to exit: "

active = True

while active:
    message = input(prompt)

    if message != "quit":
        print(f"Added {message} to your pizza.")   

    if message == "quit":
           active = False
    
# Using a break statement.
prompt = "\nPlease enter your pizza toppings."
prompt += "\nEnter 'quit' to exit: "

message = ""

while message!= "quit":
    message = input(prompt)

    if message != "quit":
        print(f"Added {message} to your pizza.")   

    if message == "quit":
           break
# Greeting the user by taking their name as an input.
name = input("Please enter your name: ")
print(f"Hello {name}!")

# Using a multiline prompt to relay a clear message to the user regarding the input.
prompt = "If you share your name, we can personalize the messsage you see."
prompt += "\nWhat is your first name? "

name = input(prompt)
print(f"Hello {name}!")
# Prompt a user to enter their age depending on which we output the movie ticket cost using a while loop.
prompt = "\nPlease enter your age."
prompt += "\nEnter 'quit' to exit: "

age = ""

while age != "quit":
    age = input(prompt)

    if age != "quit":
        age = int(age)
        if age < 3:
            print("Your ticket is free.")
        elif age <= 12:
            print("Your ticket is $10.")
        else:
            print("Your ticket is $15")
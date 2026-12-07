# Using break statement to exit the while loop.
prompt = "\nPlease enter name of all the cities you have visitied."
prompt += "\n Please enter 'quit' to exit. "

while True:
    city = input(prompt)
    if city == "quit":
        break
    else:
        print(f"I would like to visit {city.title()}.")
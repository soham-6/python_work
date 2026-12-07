# Create a poll using a while loop and store the results in a dictinary.
responses = {}
poll_active = True

while poll_active:
    name = input("\nPlease enter your name: ")
    response = input("Which mountain would you like to climb? ")

    responses[name] = response

    repeat = input("Would you like the next person to take the poll (yes/no)? ")

    if repeat == "no":
        poll_active = False

print("\nPoll Results: ")
for name, response in responses.items():
    print(f"{name} would like to climb {response}")
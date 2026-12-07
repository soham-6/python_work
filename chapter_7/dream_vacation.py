# Create a poll for users to enter their dream vacation.
vacation = {}
active = True

while active:
    name = input("\n Please enter your name: ")
    place = input("Enter the place you would like to visit for vacation: ")

    vacation[name] = place

    repeat = input("Would you like the next person to take the poll (yes/no)? ")
    if repeat == "no":
        active = False

print("\nPoll results:")
for name, place in vacation.items():
    print(f"{name.title()} would like to visit {place.title()}.")
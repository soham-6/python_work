# Using the input function to check the user height.
height = input("How tall are you, in inches? ")
height = int(height)

if height >= 48:
    print("You're tall enough to ride.")
else:
    print("Sorry you're not tall enough to ride.")
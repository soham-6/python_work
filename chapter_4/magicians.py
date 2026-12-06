# Creat a list of magicians.
magicians = ["alys", "david", "carolina"]

# Apply for loop to print the names of the magicians.
for magician in magicians:
    print(magician)

# Apply for loop to print messages for individual magicians.
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")

# Apply for loop to print multiple messages for individual magicians.
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"{magician.title()}, that was a great show!\n")

# Add a common statement at the end of the for loop.
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"{magician.title()}, that was a great show!\n")

print("Thankyou everyone for the show!")
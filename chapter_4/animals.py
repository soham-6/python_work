# Create a list of animals.
animals = ["dog", "cat", "hamster"]

# Print the list item names, then the statement regarding each character and finally a common statement.
for animal in animals:
    print(animal.title())

for animal in animals:
    print(f"A {animal.title()} would make a great pet.\n")

print("All of these animals would make a great pet.")
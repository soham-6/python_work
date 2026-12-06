# Create a dictionary to store people's favorite number.
favorite_number = {
    "Andy": 10,
    "Brian": 20,
    "Carl": 30,
    "Dan": 40,
    "Eli": 50
}

print(f"Andy's favorite number is {favorite_number["Andy"]}.")
print(f"Brian's favorite number is {favorite_number["Brian"]}.")
print(f"Carl's favorite number is {favorite_number["Carl"]}.")
print(f"Dan's favorite number is {favorite_number["Dan"]}.")
print(f"Eli's favorite number is {favorite_number["Eli"]}.")

# Let each person have more than one favorite number stored in a list.
favorite_numbers = {
    "Andy": [10, 60],
    "Brian": [20, 70],
    "Carl": [30, 80],
    "Dan": [40, 90],
    "Eli": [50, 100]
}

for name, favorite_number in favorite_numbers.items():
    print(f"Name: {name.title()}")
    print(f"Favorite number: ")
    for number in favorite_number:
        print(number, end=" ")
    print()
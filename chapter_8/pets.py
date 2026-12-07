# Create a function that takes positional arguments.
def describe_pets(animal_type, pet_name):
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pets("hamster", "harry")
describe_pets("dog", "sheru")

# Create a function that takes keyword arguments.
def describe_pets(animal_type, pet_name):
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pets(animal_type="hamster", pet_name="harry")

# Create a function that has default values.
def describe_pets(pet_name, animal_type="dog"):
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pets("sheru")
describe_pets("harry", "hamster")
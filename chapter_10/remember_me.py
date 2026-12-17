# Write a program to store the username in a JSON file and then load it.

from pathlib import Path

import json

path = Path("txt_files/username.json")
# if path.exists():
#     contents = path.read_text()
#     user = json.loads(contents)
#     print(f"Welcome back {user}!")
# else:
#     user = input("Enter your username: ")
#     contents = json.dumps(user)
#     path.write_text(contents)
#     print(f"We'll remember you when you come back, {user}.")

# Refactoring
def get_stored_username(path):
    """Retrieve the stored username."""
    if path.exists():
        user = {}
        contents = path.read_text()
        user = json.loads(contents)
        return user
    else:
        None

def get_new_username(path):
    """Create a new username json file."""
    user = {}
    print("Enter your username, age and city.")
    user["name"] = input("Please enter your name: ")
    user["age"] = input("Please enter your age: ")
    user["city"] = input("Please enter your city: ")
    contents = json.dumps(user)
    path.write_text(contents)
    return user

def greet_user(path):
    """Greet the user."""
    user = {}
    user = get_stored_username(path)
    if user:
        verification = input(f"Is f{user["name"]} your username? (yes/no)")
        if verification == "yes":
            print(f"Welcome back {user["name"]} from {user["city"]}!")
        else:
            user = get_new_username(path)
            print(f"We'll remember you when you come back, {user["name"]} from {user["city"]}.")
    else:
        user = get_new_username(path)
        print(f"We'll remember you when you come back, {user["name"]} from {user["city"]}.")

greet_user(path)
# Use JSON file to store and load user's favorit numbers.

from pathlib import Path

import json

def get_favorite_number(path):
    """Store the user's favorite number."""
    favorite_number = input("Enter your favorite number: ")
    contents = json.dumps(favorite_number)
    path.write_text(contents)

def show_favorite_number(path):
    """Display the user's favorite number."""
    contents = path.read_text()
    favorite_number = json.loads(contents)
    return favorite_number

path = Path("txt_files/favorite_number.json")
if path.exists():
    favorite_number = show_favorite_number(path)
    print(f"Your favorite number is {favorite_number}.")
else:
    get_favorite_number(path)
    print("We'll remember your favorite number next time.")
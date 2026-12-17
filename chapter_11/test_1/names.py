"""Import the get_formatted_name function and generate full names using while loop."""

from chapter_11.test_1.name_function import get_formatted_name

print("Enter 'quit' to exit.")
while True:
    first = input("Enter first name: ")
    if first == "quit":
        break
    last = input("Enter last name: ")
    if last == "quit":
        break
    formatted_name = get_formatted_name(first, last)
    print(f"Hello {formatted_name}!")
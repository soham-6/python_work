# Create a function format full name.
def get_formatted_name(first_name, last_name):
    """Return full name, neatly formatted."""
    full_name = f"{first_name} {last_name}"
    return full_name.title()

musician = get_formatted_name("jimi", "hendrix")
print(musician)

# Adding middle name via optional argument.
def get_formatted_name(first_name, last_name, middle_name=""):
    """Return full name, neatly formatted."""
    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"
    return full_name.title()

musician = get_formatted_name("john", "hooker", "lee")
print(musician)

# Using a function with a while loop.
while True:
    print("\nPlease enter your name.")
    print("\n Press 'q' at any time to quit.")

    f_name = input("Enter first name: ")
    if f_name == "q":
        break

    l_name = input("Enter last name: ")
    if l_name == "q":
        break

    formatted_name = get_formatted_name(f_name, l_name)
    print(f"\nHello, {formatted_name}!")
# Create a list and pass it to the function.
def greet_users(names):
    """List every person in the list individually."""
    for name in names:
        message = f"Hello, {name.title()}!"
        print(message)

usernames = ["hannah", "ty", "margot"]
greet_users(usernames)
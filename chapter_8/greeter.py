# Create a function that prints a greeting everytime you call it.
def greet_user():
    """Display a simple greeting."""
    print("Hello!")

greet_user()

# Passing information to the function.
def greet_user(username):
    """Display a simple greeting."""
    print(f"Hello, {username.title()}!")

greet_user("jesse")
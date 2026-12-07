# Create a function with a default value for the parameter size.
def make_shirt(size="large", message="I love Python."):
    """Use default value to display the size and message of the shirt."""
    print(f"\nThe size of the t-shirt is {size}.")
    print(f"The message on the t-shirt is: '{message}'.")

make_shirt()
make_shirt("medium")
make_shirt("small", "Being Human")
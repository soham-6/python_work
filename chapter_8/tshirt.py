# Create a function that that takes positional arguments regarding the size and message on a t-shirt.
def tshirt(size, message):
    """Use default value to display the size and message of the t-shirt."""
    print(f"\nThe size of the t-shirt is {size}.")
    print(f"The message on the t-shirt is: '{message}'.")

tshirt(36, "Being Human")

# Create a function that that takes keyword arguments regarding the size and message on a t-shirt.
def tshirt(size, message):
    """Use default value to display the size and message of the t-shirt."""
    print(f"\nThe size of the t-shirt is {size}.")
    print(f"The message on the t-shirt is: '{message}'.")

tshirt(size=36, message="Being Human")
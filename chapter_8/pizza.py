# Passing an arbitary number of arguments to a function.
def make_pizza(*toppings):
    """Print the tuple of toppings that have been requested."""
    print(toppings)

make_pizza("pepperoni")
make_pizza("mushrooms", "green pepper", "extra cheese")

# Describe the pizza being made.
def make_pizza(*toppings):
    """Print the tuple of toppings that have been requested along with pizza."""
    print("\nThe following toppings have been added to your pizza:")
    for topping in toppings:
        print(f"-{topping}")

make_pizza("pepperoni")
make_pizza("mushrooms", "green pepper", "extra cheese")

# Mixing positional and arbitary arguments.
def make_pizza(size, *toppings):
    """Print the size and tuple of toppings that have been requested."""
    print(f"\nYour {size} inch pizza has the following toppings:")
    for topping in toppings:
        print(f"-{topping}")

make_pizza(12, "pepperoni")
make_pizza(16, "mushrooms", "green pepper", "extra cheese")
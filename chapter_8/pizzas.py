def make_pizza(size, *toppings):
    """Print the size and tuple of toppings that have been requested."""
    print(f"\nYour {size} inch pizza has the following toppings:")
    for topping in toppings:
        print(f"-{topping}")
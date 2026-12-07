# Remove all instances of pastrami from sandwich_orders list using while loop.
sandwich_orders = ["pastrami", "tuna sandwich", "pastrami", "grilled sandwich", "pastrami", "chicken sandwich", "pastrami", "veggie sandwich"]

while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")

print(sandwich_orders)
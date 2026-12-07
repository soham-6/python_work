# Sandwich prepration and order confirmation using while loop.
sandwich_orders = ["tuna sandwich", "grilled sandwich", "chicken sandwich", "veggie sandwich"]
finished_sandwiches = []

while sandwich_orders:
    prepare = sandwich_orders.pop()
    print(f"Currently preparing: {prepare}.")
    finished_sandwiches.append(prepare)

print("The followinf sandiwiches are ready to be served:")
for finished_sandwich in finished_sandwiches:
    print(finished_sandwich)
# Check for inequality in the requested toppings.
requested_toppings = "mushrooms"
if requested_toppings != "anchovies":
    print("Hold the anchovies!\n")

# Testing multiple conditions.
requested_toppings = ["mushrooms", "extra cheese"]
if "mushrooms" in requested_toppings:
    print("Adding mushrooms.")
if "pepperoni" in requested_toppings:
    print("Adding pepperoni.")
if "extra cheese" in requested_toppings:
    print("Adding extra cheese.")

print("\nYour pizza is ready.")

# Checking for special items in a list using if statement.
requested_toppings = ["pepperoni", "green peppers", "extra cheese"]
for requested_topping in requested_toppings:
    if requested_topping == "green peppers":
        print(f"Sorry we are out of {requested_topping}.")
    else:
        print(f"Adding {requested_topping}.")
print("Your pizza is ready.")

# Checking that the list is not empty using if statement.
requested_toppings = []
if requested_toppings:
    for requested_topping in requested_toppings:
        print(f"Adding {requested_topping}.")
        print("Your pizza is ready.")
else:
    print("Do you want a plain pizza?")

# Using multiple lists.
availabel_toppings = ["pepperoni", "green peppers", "mushrooms", "extra cheese"]
requested_toppings = ["mushrooms", "french fries", "extra cheese"]

for requested_topping in requested_toppings:
    if requested_topping in availabel_toppings:
        print(f"Adding {requested_topping}.")
    else:
        print(f"Sorry we dont have {requested_topping}.")

print("Finished making your pizza!")
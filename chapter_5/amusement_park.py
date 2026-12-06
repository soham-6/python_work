# Amusement parl ticket costing as per age using if-elif-else chain.
age = 12
if age < 4:
    print("Your admission costs $0.") 
elif age < 18:
    print("Your admission costs $25.") 
else:
    print("Your admission costs $40.") 

# Optimal code for above.
age = 12
if age < 4:
    price = 0 
elif age < 18:
    price = 25 
else:
    price = 40
print(f"Your admission costs ${price}.")


# Using multiple elif blocks.
age = 12
if age < 4:
    price = 0 
elif age < 18:
    price = 25 
elif age < 65:
    price = 40
else:
    price = 20
print(f"Your admission costs ${price}.")

# Omitting the else block.
if age < 4:
    price = 0 
elif age < 18:
    price = 25 
elif age < 65:
    price = 40
elif age >= 65:
    price = 20
print(f"Your admission costs ${price}.")
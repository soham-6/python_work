# Creating conditional tests and printing their result, their description and my prediction for each test.
# Test 1: Test Equality with strings.
car = "Audi"
if car == "Audi":
    print("True")
else:
    print("False")
print("Check whether car = 'Audi'.")
print("My prediction is True.\n")

# Test 2: Test Equality with strings.
car = "Audi"
if car == "BMW":
    print("True")
else:
    print("False")
print("Check whether car = 'BMW'.")
print("My prediction is False.\n")

# Test 3: Test Inequality with strings.
car = "Subaru"
if car != "Audi":
    print("True")
else:
    print("False")
print("Check whether car != 'Audi'.")
print("My prediction is True.\n")

# Test 4: Test Inequality with strings.
car = "Audi"
if car != "Audi":
    print("True")
else:
    print("False")
print("Check whether car != 'Audi'.")
print("My prediction is False.\n")

# Test 5: Check case sensitivity.
car = "Audi"
if car == "audi":
    print("True")
else:
    print("False")
print("Check whether car = 'audi'.")
print("My prediction is False.\n")

# Test 6: Test lower() method to eliminate case sensitivity.
car = "Audi"
if car.lower() == "audi":
    print("True")
else:
    print("False")
print("Check whether car = 'audi'.")
print("My prediction is True.\n")

# Test 7: Numerical tests including equality, inequality, less than, less than equal to, greater than and greater than equal to.
# Equality
age = 20
if age == 20:
    print("True")
else:
    print("False")
print("Check whether age = 20.")
print("My prediction is True.\n")

# Inequality
age = 20
if age != 20:
    print("True")
else:
    print("False")
print("Check whether age != 20.")
print("My prediction is False.\n")

# Less than
age = 18
if age < 20:
    print("True")
else:
    print("False")
print("Check whether age < 20.")
print("My prediction is True.\n")

# Less than equal to
age = 22
if age <= 20:
    print("True")
else:
    print("False")
print("Check whether age <= 20.")
print("My prediction is False.\n")

# Greater than
age = 18
if age > 20:
    print("True")
else:
    print("False")
print("Check whether age > 20.")
print("My prediction is False.\n")

# Greater than equal to 
age = 25
if age >= 20:
    print("True")
else:
    print("False")
print("Check whether age >= 20.")
print("My prediction is True.\n")

# Test 8: Test using the and keyword.
age_0 = 18
age_1 = 20
if (age_0 >= 18) and (age_1 >= 18):
    print(True)
else:
    print("False")
print("Check whether age >= 18 for both.")
print("My prediction is True.\n")

# Test 9: Test using the or keyword.
age_0 = 18
age_1 = 20
if (age_0 < 18) and (age_1 < 18):
    print(True)
else:
    print("False")
print("Check whether age < 18 for both.")
print("My prediction is False.\n")

# Test 10: Test whether an item is in the list or not in the list:
toppings = ["pepperoni", "mushrooms", "jalapenos"]
ordered_toppings = ["mushrooms", "pepperoni", "extra cheese"]
for topping in ordered_toppings:
    if topping in toppings:
        print(f"{topping} is availabel.")
    else:
        print(f"Sorry we are currently out of {topping}.")
print("Check whether the ordered toppings are availabel.")
print("My prediction is mushrooms and pepperoni are availabel while extra cheese is not availabel.\n")
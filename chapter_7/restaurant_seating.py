# Taking input from the user regarding the number of diners.
diner_number = input("How many people are there in your dining group? ")
diner_number = int(diner_number)

if diner_number > 8:
    print("Sorry! You need to wait for a table.")
else:
    print("Your table is ready.")
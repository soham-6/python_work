# Taking a number input from the user to determine if its an even or odd number.
number = input("Enter a number, and I'll tell you if it's even or odd. ")
number = int(number)

if number % 2 == 0:
    print(f"The number {number} is even.")
else:
    print(f"The number {number} is odd.")
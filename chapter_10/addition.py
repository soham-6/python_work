# A program to add two numbers by taking user input and handle ValueError.
print("Enter two numbers to add.")
print("Enter 'quit' to exit.")

while True:
    first_number = input("Enter first number: ")
    if first_number == "quit":
        break
    second_number = input("Enter second number: ")
    if second_number == "quit":
        break
    try:
        addition = int(first_number) + int(second_number)
    except ValueError:
        print("Please enter a number.")
    else:
        print(addition)
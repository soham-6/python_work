# A program for integer division that handles exception.
print("Give me two number and I'll divide them.")
print("Enter 'quit' to exit.")

while True:
    first_number = input("Enter first number: \n")
    if first_number == "quit":
        break
    second_number = input("Enter second number: \n")
    if second_number == "quit":
        break
    try:
        answer = int(first_number) / int(second_number)
    except ZeroDivisionError:
        print("You can't divide by zero!")
    else:
        print(answer)
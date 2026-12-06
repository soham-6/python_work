# Create a list of numbers and print its ordinals using if-elif-else chain.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
for number in numbers:
    print(number)

for number in numbers:
    if number == 1:
        print("1st")
    elif number == 2:
        print("2nd")
    elif number == 3:
        print("3rd")
    else:
        print(f"{number}th")
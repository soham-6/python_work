# Count numbers 1 to 5 using while loop.
current_number = 1
while current_number <= 5:
    print(current_number)
    current_number += 1
print()

# Using continue to print only odd numbers in a range.
current_number = 0
while current_number < 10:
    current_number += 1

    if current_number % 2 == 0:
        continue
    
    print(current_number)
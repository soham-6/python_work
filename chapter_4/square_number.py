# Create a list of square of numbers using range function.
squares = []

for value in range(1, 11):
    square = value ** 2
    squares.append(square)

print(squares)

# Another method to do the same and minimizing the code.
squares = []

for value in range(1, 11):
    squares.append(value ** 2)

print(squares)
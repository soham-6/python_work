# Use list comprehension to create a list of cubes from number 1-10.
cubes = [value ** 3 for value in range(1, 11)]
for cube in cubes:
    print(cube)
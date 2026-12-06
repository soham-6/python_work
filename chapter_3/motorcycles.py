# Creating a list of motorcycles.
motorcycles = ["honda", "yamaha", "suzuki"]
print(motorcycles)

# Modifying a element in the list.
motorcycles[0] = "ducati"
print(motorcycles)

# Appending elements to the end of the list.
motorcycles = ["honda", "yamaha", "suzuki"]
motorcycles.append("ducati")
print(motorcycles)

# Appending elements to an empty list.
motorcycles = []

motorcycles.append("honda")
motorcycles.append("yamaha")
motorcycles.append("suzuki")

print(motorcycles)

# Inserting elements into a list.
motorcycles = ["honda", "yamaha", "suzuki"]
motorcycles.insert(0, "ducati")
print(motorcycles)

# Removing an item using the del statement.
motorcycles = ["honda", "yamaha", "suzuki"]
del motorcycles[1]
print(motorcycles)

# Removing an item using the pop() method.
motorcycles = ["honda", "yamaha", "suzuki"]
popped_motorcycle = motorcycles.pop()
print(motorcycles)
print(popped_motorcycle)

# Storing popped item.
motorcycles = ["honda", "yamaha", "suzuki"]
last_owned = motorcycles.pop()
print(f"The last motorcyle I owned was a {last_owned.title()}.")

# Popping items from any position in the list.
motorcycles = ["honda", "yamaha", "suzuki"]
first_owned = motorcycles.pop(0)
print(f"The first motorcycle I owned was a {first_owned.title()}.")

# Removing an item by value.
motorcycles = ["honda", "yamaha", "suzuki", "ducati"]
print(motorcycles)

motorcycles.remove("ducati")
print(motorcycles)

# Removing a value from the list stored ina variable.
motorcycles = ["honda", "yamaha", "suzuki", "ducati"]
too_expensive = "ducati"
motorcycles.remove(too_expensive)
print(motorcycles)
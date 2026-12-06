# Creating a list for bicycles. 
bicycles = ["trek", "cannondale", "redline", "specialized"]
print(bicycles)

# Accessing a list element.
print(bicycles[0]) 

# Formatting list element using string method.
print(bicycles[0].title())

# Accessing elements in the list at other positions.
print(bicycles[1])
print(bicycles[2])

# Accessing the last element of the list.
print(bicycles[-1])

# Using individual values from a list.
message = f"My first bicycle was a {bicycles[0].title()}."
print(message)
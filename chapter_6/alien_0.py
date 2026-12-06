# Create a dictionary defining an alien's color and points.
alien_0 = {"color": "green", "points": 5}

# Print the dictionary.
print(alien_0) 
print()

# Print the values for the respective keys of the alien_0 dictionary i.e. accessing values of the dictionary.
print(alien_0["color"])
print(alien_0["points"])

new_points = alien_0["points"]
print(f"\nYou just earned {new_points} points.\n")

# Adding new ky-value pairs to the dictionary.
alien_0["x_position"] = 0
alien_0["y_position"] = 25
print(alien_0)
print()

# Starting with an empty dictionary.
alien_0 = {}
alien_0["color"] = "green"
alien_0["points"] = 5
print(alien_0)

# Modifying values in a dictionary.
print(f"\nThe alien is {alien_0["color"]}.")
alien_0["color"] = "yellow"
print(f"The alien is now {alien_0["color"]}.\n")

alien_0 = {"x_position":0, "y_position": 25, "speed": "medium"}
print(alien_0)
print(f"Original position: {alien_0["x_position"]}")
if alien_0["speed"] == "slow":
    x_increment = 1
elif alien_0["speed"] == "medium":
    x_increment = 2
else:
    x_increment = 3
alien_0["x_position"] = alien_0["x_position"] + x_increment
print(f"New position: {alien_0["x_position"]}\n")

# Removing key-value pairs.
print(alien_0)
del alien_0["speed"]
print(alien_0)
print()

# Using get() method to access values.
print(alien_0.get("x_position"))
print(alien_0.get("speed"))
speed = alien_0.get("speed", "No point value assigned.")
print(speed)
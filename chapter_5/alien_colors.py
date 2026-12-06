# Create a variable alien_color and assign it a color value.
alien_color = "green"
# Check whether the aleins color is green.
if alien_color == "green":
    print("Player earned +5 points!")

# Condition failure.
alien_color = "red"
if alien_color == "green":
    print("Player earned +5 points!")

# if-else block for the alien_color.
alien_color = "green"
if alien_color == "green":
    print("Player earned +5 points for shooting the alien!")
else:
    print("Player earned +10 points!")

alien_color = "yellow"
if alien_color == "green":
    print("Player earned +5 points for shooting the alien!")
else:
    print("Player earned +10 points!")

# if-elif-else chain for the alien color.
alien_color = "green"
if alien_color == "green":
    print("Player earned +5 points!")
elif alien_color == "yellow":
    print("Player earned +10 points!")
else:
    print("Player earned +15 points!")

alien_color = "yellow"
if alien_color == "green":
    print("Player earned +5 points!")
elif alien_color == "yellow":
    print("Player earned +10 points!")
else:
    print("Player earned +15 points!")

alien_color = "red"
if alien_color == "green":
    print("Player earned +5 points!")
elif alien_color == "yellow":
    print("Player earned +10 points!")
else:
    print("Player earned +15 points!")
# Removing multiple same items from a list.
pets = ["cat", "dog", "cat", "fish", "cat", "rabbit", "cat"]

while "cat" in pets:
    pets.remove("cat")

print(pets)
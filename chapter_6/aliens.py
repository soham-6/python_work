# Creating a list of aliens each consisting of an indiviual dictionary.
alien_0 = {"color": "green", "points": 5}
alien_1 = {"color": "yellow", "points": 10}
alien_2 = {"color": "red", "points": 15}

aliens = [alien_0, alien_1, alien_2]

for alien in aliens:
    print(alien)

# Using range function to create a fleet of 30 aliens.
aliens = []
for alien_number in range(30):
    new_alien = {"color": "green", "points": 5, "speed": "slow"}
    aliens.append(new_alien)
print()

for alien in aliens[:3]:
    if alien["color"] == "green":
        alien["color"] = "yellow"
        alien["points"] = 10
        alien["speed"] = "medium"
    elif alien["color"] == "yellow":
            alien["color"] = "red"
            alien["points"] = 15
            alien["speed"] = "fast"

for alien in aliens[:5]:
    print(alien)
print("...\n")

print(f"Total number of aliens: {len(aliens)}")
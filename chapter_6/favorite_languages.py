# Create a dictionary called favorite_languages i.e a dictionary of similar objects.
favorite_languages = {
    "jen": "python",
    "sarah": "c",
    "edward": "rust",
    "phil": "python"
}

language = favorite_languages["sarah"].title()
print(f"Sarah's favorite language is {language}.\n")

# Looping through the favorite_languages list.
for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}.")
print()

# Looping through all the keys in the favorite_languages list.
for name in favorite_languages.keys():
    print(name.title()) 
print()

# Accessing a value inside a key from a loop.
friends = ["phil", "sarah"]
for name in favorite_languages.keys():
    if name in friends:
        print(f"Hi {name.title()},\n I see your favorite language is {favorite_languages[name].title()}.")
    else:
        print(f"Hi, {name.title()}.")
print()

# Looping through all the keys in the favorite_languages list in particular order.
for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, Thankyou for thaking the poll.")
print()

# Looping through all the values in the favorite_languages list.
for language in favorite_languages.values():
    print(language.title())
print()
# Avoid duplication by using set.
for language in set(favorite_languages.values()):
    print(language.title())
print()

# Adding people to take the poll from the people list.
people = ["andy", "sarah", "brian", "jen", "carl", "edward", "phil", "eli"]
for person in people:
    if person in favorite_languages.keys():
        print(f"{person.title()}, Thankyou for taking the poll.")
    else:
        print(f"{person.title()}, Please take part in the poll.")

# Creating a list inside a dictionary.
favorite_languages = {
    "jen": ["python", "rust"],
    "sarah": ["c"],
    "edward": ["go", "rust"],
    "phil": ["python", "haskel"]
}

for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite languages are:")
    for l in language:
        print(f"\t{l.title()}")
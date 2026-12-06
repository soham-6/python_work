# Create a dictionary containing a person's information.
person_0 = {
    "first_name": "soham",
    "last_name": "daware",
    "age": 21,
    "city": "mumbai"
}

# Print all values stored in the dictionary.
print(person_0["first_name"].title())
print(person_0["last_name"].title())
print(person_0["age"])
print(person_0["city"].title())
print()

# Create a list of dictionaries.
person_0 = {
    "first_name": "andy",
    "last_name": "brian",
    "age": 21,
    "city": "london"
}

person_1 = {
    "first_name": "paul",
    "last_name": "vie",
    "age": 21,
    "city": "paris"
}

person_2 = {
    "first_name": "carl",
    "last_name": "johns",
    "age": 21,
    "city": "new york"
}

people = [person_0, person_1, person_2]

for person in people:
    full_name  = f"{person["first_name"]} {person["last_name"]}"
    age = person["age"]
    city = person["city"]
    print(f"Full Name: {full_name.title():}")
    print(f"Age: {age}")
    print(f"City: {city.title()}")
    print()

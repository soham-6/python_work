# Create a dictionary that stores list of a person's favorite places as value.
favorite_places = {
    "andy": ["mumbai", "london", "new york"],
    "brian": ["new orleans", "moscow", "paris"],
    "carl": ["mexico city", "brazil"],
    "dan": ["chandigarh"]
}

for name, favorite_place in favorite_places.items():
    print(f"Name: {name.title()}")
    print(f"Favorite Place:")
    for place in favorite_place:
        print(f"\t{place.title()}")
    
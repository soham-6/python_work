# Create a dictionary with city name as key and another dictionary city information as values.
cities = {
    "tokyo": {
        "country": "japan",
        "approximate_population": "37000000",
        "fun-fact": "Shibuya Crossing sees 3,000 pedestrians per green light."
    },
    "paris": {
        "country": "france",
        "approximate_population": "11400000",
        "fun-fact": "The Eiffel Tower grows taller during hot summers."
    },
    "cairo": {
        "country": "egypt",
        "approximate_population": "23500000",
        "fun-fact": "The Great Pyramid of Giza sits right outside."
    },
    "sydney": {
        "country": "australia",
        "approximate_population": "5300000",
        "fun-fact": "Its Opera House has over one million tiles."
    },
    "sao paulo": {
        "country": "brazil",
        "approximate_population": "23200000",
        "fun-fact": "It has the largest Japanese community outside Japan."
    }
}

for city, city_information in cities.items():
    print(f"City: {city.title()}")
    for city_title, city_info in city_information.items():
        print(f"{city_title.title()}: {city_info.title()}")
    print()
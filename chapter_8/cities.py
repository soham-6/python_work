# Create a function accepting 2 parameters city and country and let the country have a default value.
def describe_city(city, country="India"):
    """Describe a city by it's country."""
    print(f"{city} is in {country}.")

describe_city("Mumbai")
describe_city("Delhi")
describe_city("Paris", "France")
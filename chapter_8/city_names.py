# Create a function stating a city and it's country.
def city_country(city, country):
    """Describe a city by its country."""
    return f"{city.title()}, {country.title()}"

city_name = city_country("santiago", "chile")
print(city_name)
city_name = city_country("mumbai", "india")
print(city_name)
city_name = city_country("san francisco", "brazil")
print(city_name)
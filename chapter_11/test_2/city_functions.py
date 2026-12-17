"""A module for to generate the 'City, Country' string."""

def get_city_country(city, country, population=""):
    """Return a formatted 'City, Country' string."""
    if population:
        formatted_string = f"{city.title()}, {country.title()} - population {population}"
    else:
        formatted_string = f"{city.title()}, {country.title()}"
    return formatted_string
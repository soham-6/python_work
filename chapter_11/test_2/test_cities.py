from city_functions import get_city_country

def test_city_country():
    formatted_string = get_city_country("santiago", "chile")
    assert formatted_string == "Santiago, Chile"

def test_city_population_country():
    formatted_string = get_city_country("santiago", "chile", 5000000)
    assert formatted_string == "Santiago, Chile - population 5000000"
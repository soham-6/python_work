# Creating a function that stores car information in a dictionary using arbitary number of keyword arguments.
def make_car(manufacturer, model_name, **features):
    features["manufacturer"] = manufacturer
    features["model name"] = model_name
    return features

car = make_car("subaru", "outback", color="blue", tow_package=True)
print(car)
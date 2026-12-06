# Create a list of cars.
cars = ["audi", "bmw", "subaru", "toyota"]
# Print "bmw" in uppercase and the rest in titlecase using for loop and if else condition.
for car in cars:
    if car == "bmw":
        print(car.upper())
    else:
        print(car.title())

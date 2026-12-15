# Creating a class to represent a car.
class Car:
    """A simple attempt to model a car."""
    def __init__(self, brand, model, year):
        """Initialise the car describing attributes."""
        self.brand = brand
        self.model = model
        self.year = year
        self.odometer_reading = 23

    def get_descriptive_name(self):
        """Returns full formatted name of the car."""
        long_name = f"{self.brand} {self.model} {self.year}"
        return long_name.title()

    def read_odometer(self):
        """Print the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """Set the odometer reading to the given value."""
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't rollback on odometer!")

    def increment_odometer(self, miles):
        """Add miles on to the existing odometer."""
        if miles >= 0:
            self.odometer_reading += miles
        else:
            print("You can't rollback on odometer!")

    def fill_gas_tank(self):
        """Indicates the driver to fill the tank."""
        print("Please fill the gas tank!")

# Create an instance.
my_car = Car("audi", "a4", 2024)

print(my_car.get_descriptive_name())

my_car.read_odometer()

# Modifying attributes value through a method.
my_car.update_odometer(40)
my_car.read_odometer()

# Incrementing the mileage.
my_car.increment_odometer(20)
my_car.read_odometer()
print()

class Battery:
    """A simple attempt to model a battery for an electric car."""
    def __init__(self, battery_size=40):
        """Initialise the battery size attribute."""
        self.battery_size = battery_size

    def describe_battery(self):
        """Display the battery size."""
        print(f"This car has a {self.battery_size} kWh battery.")

    def get_range(self):
        """Display the range based on the battery size."""
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225
        print(f"This car can go up to {range} miles on a full charge.")

    def upgrade_battery(self):
        """Upgrade the battery if not upgraded already."""
        if self.battery_size != 65:
            self.battery_size = 65

# Creating a child class using inheritance.
class ElectricCar(Car):
    """Represent aspects of a car, specific to electric cars."""
    def __init__(self, brand, model, year):
        """Initialise attributes of the parent class."""
        """Then initialise attributes specific to an electrics car."""
        super().__init__(brand, model, year)
        # self.battery_size = 40
        # Instances as attributes.
        self.battery = Battery()

    # def describe_battery(self):
    #     """Display the battery size."""
    #     print(f"This car has a {self.battery_size} kWh battery.")

    # Overriding methods from the parent class.
    def fill_gas_tank(self):
        """Electric cars don't have gas tank."""
        print("This car doesn't have a gas tank!")

# Creating an instance of the child class.
my_leaf = ElectricCar("nissan", "leaf", 2024)
print(my_leaf.get_descriptive_name())
# my_leaf.describe_battery()
my_leaf.fill_gas_tank()
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()
my_leaf.battery.upgrade_battery()
my_leaf.battery.get_range()
# Create a class modelling a restaurant.
class Restaurant:
    """A simple attempt to model a restaurant."""
    def __init__(self, restaurant_name, cuisine_type):
        """Initialize the restaurant name and it's cuisine type."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 20

    def describe_restaurant(self):
        """Describe the restaurant's name and it's cuisine."""
        print(f"{self.restaurant_name.title()} is specialized in {self.cuisine_type.title()} cuisine.")

    def open_restaurant(self):
        """Indicates that the restaurant is now open for service."""
        print(f"{self.restaurant_name.title()} is now open for service.")

    def read_number_served(self):
        """Displays the number of customers that have been served."""
        print(f"{self.restaurant_name.title()} has served {self.number_served} customers today.")

    def set_number_served(self, number):
        """Sets the number of customers that have been served."""
        self.number_served = number

    def increment_number_served(self, increment):
        """Increments the number of customers that have been served."""
        self.number_served += increment    

# Creating an instance of the class.
bk = Restaurant("burger king", "fast food")

# Accessing class attributes.
print(f"This restaurant's name is {bk.restaurant_name.title()}.")
print(f"{bk.restaurant_name.title()} is specialized in {bk.cuisine_type.title()} cuisine.")
print()

# Calling class functions.
bk.describe_restaurant()
bk.open_restaurant()
print()

# Creating multiple instances.
mcd = Restaurant("McDonald's", "fast food")
mcd.describe_restaurant()

wok_china = Restaurant("wok china", "chinese")
wok_china.describe_restaurant()

maharaja = Restaurant("maharaja", "indian")
maharaja.describe_restaurant()
print()

# Modifying a class attribute value directly.
bk.read_number_served()

# Modifiying a class attribute value through a method.
bk.set_number_served(40)
bk.read_number_served()

# Incrementing a class attribute through a method.
bk.increment_number_served(40)
bk.read_number_served()
print()

# Creating a child class.
class IceCreamStand(Restaurant):
    """A simple attempt to model an icecream stand."""
    def __init__(self, restaurant_name, cuisine_type):
        """Initialise parent class attributes."""
        """Then initialise flavors attribute."""
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = ["kesar", "pista", "strawberry", "vanilla", "chocolate"]

    def describe_flavors(self):
        """Print the availabel ice cream flavors."""
        print("The following ice cream flavors are availabel:")
        for flavor in self.flavors:
            print(f"{flavor}")

my_icecream = IceCreamStand("IceCream", "Dessert")
my_icecream.describe_flavors()
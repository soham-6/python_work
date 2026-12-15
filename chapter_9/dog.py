# Creating a class for modelling a Dog.
class Dog:
    """A simple attempt to model a dog."""

    def __init__(self, name, age):
        """Initialize the name and age attributes."""
        self.name = name
        self.age = age

    def sit(self):
        """Simulate a dog sitting in response to the command."""
        print(f"{self.name.title()} is now sitting.")

    def roll_over(self):
        """Simulate a dog rolling over in response to the command."""
        print(f"{self.name.title()} rolled over.")

# Creating an instance (object) of the above class.
my_dog = Dog("willie", 6)

print(f"My dog's name is {my_dog.name.title()}.")
print(f"My dog is {my_dog.age} years old.")
print()

# Calling methods.
my_dog.sit()
my_dog.roll_over()
print()

# Creating multiple instances.
your_dog = Dog("lucy", 3)

print(f"Your dog's name is {your_dog.name.title()}.")
print(f"Your dog is {your_dog.age} years old.")
your_dog.sit()
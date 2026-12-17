"""A module to represent an employee class."""
class Employee():
    """A simple attempt to model an employee."""
    def __init__(self, first_name, last_name, annual_salary):
        """Initialise all the employee attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.annual_salary = annual_salary

    def give_raise(self, increment=5000):
        """Raise the annual salary."""
        self.annual_salary += increment
        return self.annual_salary
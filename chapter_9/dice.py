# Model a dice using class and random module.

from random import randint

class Die:
    """A simple attempt to model a die."""
    def __init__(self, sides=6):
        """Initialise the number of sides of the die."""
        self.sides = sides

    def roll_die(self):
        """Prints a random number from the die."""
        print(randint(1, self.sides))

die_1 = Die(6)
die_1.roll_die()
die_1.roll_die()
die_1.roll_die()
die_1.roll_die()
die_1.roll_die()
die_1.roll_die()
die_1.roll_die()
die_1.roll_die()
die_1.roll_die()
die_1.roll_die()
print()

die_2 = Die(10)
die_2.roll_die()
die_2.roll_die()
die_2.roll_die()
die_2.roll_die()
die_2.roll_die()
die_2.roll_die()
die_2.roll_die()
die_2.roll_die()
die_2.roll_die()
die_2.roll_die()
print()

die_3 = Die(20)
die_3.roll_die()
die_3.roll_die()
die_3.roll_die()
die_3.roll_die()
die_3.roll_die()
die_3.roll_die()
die_3.roll_die()
die_3.roll_die()
die_3.roll_die()
die_3.roll_die()
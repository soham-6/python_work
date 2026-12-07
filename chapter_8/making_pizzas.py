# Various methods for importing modules.

# Importing an entire module.
import pizzas

pizzas.make_pizza(16, "mushrooms", "green peppers", "extra cheese")

# Importing specific functions.
from pizzas import make_pizza

make_pizza(16, "mushrooms", "green peppers", "extra cheese")

# Using as to give a function an alias.
from pizzas import make_pizza as mp

mp(16, "mushrooms", "green peppers", "extra cheese")

# Using as to give a module an alias.
import pizzas as p

p.make_pizza(16, "mushrooms", "green peppers", "extra cheese")

# Importing all functions in a module.
from pizzas import *

make_pizza(16, "mushrooms", "green peppers", "extra cheese")
# Create a program that can read a file.
from pathlib import Path

path = Path("txt_files/pi_digits.txt")
contents = path.read_text()
print(contents)
print()

# Accessing a file's lines.
lines = contents.splitlines()
for line in lines:
    print(line)
print()

# Working with a file's contents.
pi_string = ""
for line in lines:
    pi_string += line.lstrip()
print(pi_string)
print(len(pi_string))
print()

# Working with a million digits.
path = Path("txt_files/pi_digits_million.txt")
contents = path.read_text()
lines = contents.splitlines()
pi_string = ""
for line in lines:
    pi_string += line.lstrip()
print(pi_string[:52])
print(len(pi_string))

# Finding your birthday in the pi_string.
birthday = input("Enter your birthday in the form of ddmmyy: ")
if birthday in pi_string:
    print("Your birthday appears in the first million digits of pi.")
else:
    print("Your birthday doesn't appear in the first million digits of pi.")
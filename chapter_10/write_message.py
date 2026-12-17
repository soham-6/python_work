# A program to write text in a file.

from pathlib import Path

path = Path("txt_files/programming.txt")
path.write_text("I love programming.")

# Writing multiple lines in a file.
contents = "I love programming.\n"
contents += "I like to develop games.\n"
contents += "I also like to analyse data."

path.write_text(contents)
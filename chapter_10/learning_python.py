# Read the contents of a stored file.

from pathlib import Path

path = Path("txt_files/learning_python.txt")
contents = path.read_text()
print(contents)
print()

for line in contents.splitlines():
    print(line)
print()

# Replace a word in the entire file.
contents = contents.replace("Python","C")
print(contents)
# Count common words in a txt file.

from pathlib import Path

path = Path("txt_files/alice.txt")
contents = path.read_text()
print(contents.lower().count("the"))
print(contents.lower().count("the "))
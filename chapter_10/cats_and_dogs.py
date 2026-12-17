# A program to handle FileNotFoundError.
from pathlib import Path

filenames = ["txt_files/cats.txt", "txt_files/dogs.txt"]
for filename in filenames:
    try:
        path = Path(filename)
        contents = path.read_text()
    except:
        print(f"The file {path} does not exist.")
    else:
        print(contents)
    print()
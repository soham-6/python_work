# Handling a FileNotFoundError.

from pathlib import Path

# path = Path("txt_files/alice.txt")

# try:
#     contents = path.read_text(encoding="utf-8")
# except FileNotFoundError:
#     print(f"Sorry! The file {path} does not exist")
# else:
#     words = contents.split()
#     num_words = len(words)
#     print(f"The file {path} has about {num_words} words")

def count_words(path):
    try:
        contents = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Sorry! The file {path} does not exist")
    else:
        words = contents.split()
        num_words = len(words)
        print(f"The file {path} has about {num_words} words")

filenames = ["txt_files/alice.txt", "txt_files/moby_dick.txt", "txt_files/frankenstein.txt","txt_files/the_odyssey.txt"]
for filename in filenames:
    path = Path(filename)
    count_words(path)
    print()
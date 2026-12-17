# A program to Store and Load data using JSON.

from pathlib import Path

import json

numbers = [1, 2, 3, 4, 5]

path = Path("txt_files/numbers.json")

contents = json.dumps(numbers)
path.write_text(contents)

contents = path.read_text()
numbers = json.loads(contents)
print(numbers)
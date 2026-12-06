# Creating a glossary.
glossary = {
    "python": "A simple and easy programming language.",
    "variable": "An entity assocaited with a value.",
    "list": "An ordered collection of items.",
    "if": "A control statement that proceeds based on the Boolean output.",
    "dictionary": "An ordered key-value pair collection."
}

print(f"Python:\n {glossary["python"]}\n")
print(f"Variable:\n {glossary["variable"]}\n")
print(f"List:\n {glossary["list"]}\n")
print(f"if:\n {glossary["if"]}\n")
print(f"Dictionary:\n {glossary["dictionary"]}\n")

# Looping the glossary dictionary.
for word, meaning in glossary.items():
    print(f"{word.title()}:\n\t{meaning}")
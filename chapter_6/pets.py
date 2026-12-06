# Create several dictionaries represnting different pets and store them in a list.
golden_retriever = {
    "pet": "golden retriever",
    "kind_of_animal": "dog",
    "owner": "andy"
}

husky = {
    "pet": "husky",
    "kind_of_animal": "dog",
    "owner": "brian"
}

gold_fish = {
    "pet": "gold fish",
    "kind_of_animal": "fish",
    "owner": "carl"
}

persian = {
    "pet": "persian",
    "kind_of_animal": "cat",
    "owner": "dan"
}

chimpanzee = {
    "pet": "chimpanzee",
    "kind_of_animal": "ape",
    "owner": "eli"
}

pets = [golden_retriever, husky, gold_fish, persian, chimpanzee]

for pet in pets:
    print(f"Pet: {pet["pet"].title()}")
    print(f"Kind of animal: {pet["kind_of_animal"].title()}")
    print(f"Owner: {pet["owner"].title()}")
    print()
# Creating a function that accepts a list of items on a sandwich.
def sandwich_dressing(*items):
    print("Making a sandwich with the following ingridients:")
    for item in items:
        print(f"-{item}")

sandwich_dressing("lettuce", "tuna", "barbecure sauce")
sandwich_dressing("chicken", "tandoori sauce")
sandwich_dressing("salad")
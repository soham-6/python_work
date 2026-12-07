# Create functions to move items from one list to another.
def printing_models(unprinted_designs, completed_models):
    """Shift all items from one list to another as they are printed."""
    while unprinted_designs:
        current_design = unprinted_designs.pop()
        print(f"Currently Printing: {current_design}.")
        completed_models.append(current_design)

def show_completed_models(completed_models):
    """Show all the models that were printed."""
    print("\nThe following models are printed:")
    for model in completed_models:
        print(model)

unprinted_designs = ["phone case", "robot pendant", "dodecahedron"]
completed_models = []
printing_models(unprinted_designs, completed_models)
show_completed_models(completed_models)
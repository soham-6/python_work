# Creating a function that returns a person's name as a dictionary.
def build_person(first_name, last_name):
    """Return a dictionary of information about a person."""
    person = {"first": first_name, "last": last_name}
    return person

musician = build_person("jimi", "hendrix")
print(musician)

# Adding age using dictionary.
def build_person(first_name, last_name, age=None):
    """Return a dictionary of information about a person."""
    person = {"first": first_name, "last": last_name}
    if age:
        person["age"] = age
    return person

musician = build_person("jimi", "hendrix")
musician = build_person("jimi", "hendrix", 30)
print(musician)
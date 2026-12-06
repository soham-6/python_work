# Create a list of rivers.
rivers = ["Godavari", "Ganga", "Yamuna", "Krishna", "Satluj", "Narmada"]
print(rivers)

# Accessing elements in the list.
print(rivers[0])
print(rivers[1])

# Modifying a element in the list.
rivers[1] = "Ravi"
print(rivers)

# Appending an element to the list.
rivers.append("Ganga")
print(rivers)

# Inserting and element in the list.
rivers.insert(4, "Kaveri")
print(rivers)

# Removing an item using the del statement.
del rivers[5]
print(rivers)

# Removing an item using the pop statement.
rivers.pop()
print(rivers)

# Remving an item by its value.
rivers.remove("Yamuna")
print(rivers)

# Temporarily sorting and reverse sorting the list.
print(sorted(rivers))
print(sorted(rivers, reverse=True))

# Permanently sorting and reverse sorting the list.
rivers.sort()
print(rivers)

rivers.sort(reverse=True)
print(rivers)

# Sorting the list in reverse order.
rivers.reverse()
print(rivers)

# Length of the list.
print(len(rivers))
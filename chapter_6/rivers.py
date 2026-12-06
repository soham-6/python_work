# Create a dictionary with rivers as the key and the country they flow through as the value.
rivers = {
    "nile": "egypt",
    "ganga": "india",
    "thames": "uk"
}
# Printing the key-values, keys and values using the for loop.
for river, country in rivers.items():
    print(f"The {river.title()} flows through {country.title()}.")
print()

for river in rivers.keys():
    print(river.title())
print()

for country in rivers.values():
    print(country.title())
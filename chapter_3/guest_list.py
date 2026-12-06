# Create a guest list.
guest_list = ["Andy", "Ben", "Charlie", "Dan"]
print(guest_list)

# Print a message inviting each guest to dinner.
message = f"Dinner invitation for {guest_list[0]}."
print(message)

message = f"Dinner invitation for {guest_list[1]}."
print(message)

message = f"Dinner invitation for {guest_list[2]}."
print(message)

message = f"Dinner invitation for {guest_list[3]}."
print(message)

# Remove the guest unable to make it to the dinner from the guest_list.
print(f"{guest_list[2]} is unable to make it to the dinner.")

# Replace the removed guest.
guest_list[2] = "Elle"

# Print second set of invitations.
message = f"Dinner invitation for {guest_list[0]}."
print(message)

message = f"Dinner invitation for {guest_list[1]}."
print(message)

message = f"Dinner invitation for {guest_list[2]}."
print(message)

message = f"Dinner invitation for {guest_list[3]}."
print(message)

# Print a message informing people we found a bigger dinner table.
print("A bigger dinner table was found. Hence, inviting more guests for the dinner.")

# Inserting new guests in the guest_list.
guest_list.insert(0, "Alf")
guest_list.insert(2, "Brad")
guest_list.append("Fred")

# Print third set of invitations.
message = f"Dinner invitation for {guest_list[0]}."
print(message)

message = f"Dinner invitation for {guest_list[1]}."
print(message)

message = f"Dinner invitation for {guest_list[2]}."
print(message)

message = f"Dinner invitation for {guest_list[3]}."
print(message)

message = f"Dinner invitation for {guest_list[4]}."
print(message)

message = f"Dinner invitation for {guest_list[5]}."
print(message)

message = f"Dinner invitation for {guest_list[6]}."
print(message)

# Print a message informing people that the dinner table would arrive late so only 2 guests are invited.
print("Due to late arrival of dinner table only 2 guests are invited.")

# Uninviting all people from the list except 2 by popping the list.
uninvited_guest = guest_list.pop()
message = f"Sorry {uninvited_guest} for not being able to invite you for dinner."
print(message)

uninvited_guest = guest_list.pop()
message = f"Sorry {uninvited_guest} for not being able to invite you for dinner."
print(message)

uninvited_guest = guest_list.pop()
message = f"Sorry {uninvited_guest} for not being able to invite you for dinner."
print(message)

uninvited_guest = guest_list.pop()
message = f"Sorry {uninvited_guest} for not being able to invite you for dinner."
print(message)

uninvited_guest = guest_list.pop()
message = f"Sorry {uninvited_guest} for not being able to invite you for dinner."
print(message)

# Letting the remaining 2 guests in the guest_list know they are still invited by printing the message.
message = f"{guest_list[0]} you are still invited to the dinner."
print(message)
message = f"{guest_list[1]} you are still invited to the dinner."
print(message)

print(guest_list)

# Deleting the remaining 2 guests from the guest_list.
del guest_list[0]
del guest_list[0]

# Printing the empty list.
print(guest_list)
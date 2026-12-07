# Verifying unconfirmed users and adding them to the confirmed list.
unconfirmed_users = ["Alice", "Brittany", "Candice"]
confirmed_users = []

while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    print(f"Verifying user: {current_user}")
    confirmed_users.append(current_user)

print("The following users have been verified:")
for confirmed_user in confirmed_users:
    print(confirmed_user)
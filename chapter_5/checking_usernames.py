# Check for usernames already used and usernames availabel from the two lists.
current_users = ["admin", "user_1", "user_2", "User_3", "User_4"]
new_users = ["new_user_1", "new_user_2", "new_user_3", "user_3", "user_4"]

current_users_copy = []
for current_user in current_users:
    current_user = current_user.lower()
    current_users_copy.append(current_user)

print(current_users_copy)

for new_user in new_users:
    if new_user in current_users_copy:
        print(f"{new_user} Username is not availabel. Enter another username.")
    else:
        print(f"{new_user} username is availabel.")

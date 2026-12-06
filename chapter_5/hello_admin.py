# Create a list of usernames, print special greeting to the admin and simple greeting to everyone else.
usernames = ["admin", "user_1", "user_2", "user_3", "user_4"]
for username in usernames:
    if username == "admin":
        print("Hello admin, would you like to see a status report?")
    else:
        print(f"Hello {username}, thankyou for logging in again.")

# No users condition evaluation.
if usernames:
    for username in usernames:
        if username == "admin":
            print("Hello admin, would you like to see a status report?")
        else:
            print(f"Hello {username}, thankyou for logging in again.")
else:
    print("We need to find some users!")

usernames = []
if usernames:
    for username in usernames:
        if username == "admin":
            print("Hello admin, would you like to see a status report?")
        else:
            print(f"Hello {username}, thankyou for logging in again.")
else:
    print("We need to find some users!")


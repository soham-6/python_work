# Create a file containing the list of guests provided by the user.

from pathlib import Path

path = Path("txt_files/guest.txt")
guest = input("Please enter the guest's name: ")
path.write_text(guest.title())

# Using a while loop to enter many names.
path = Path("txt_files/guest_list.txt")
prompt = ("Please enter the guest's name.\n")
prompt += ("Please enter 'quit' to exit: ")
guests = ""
while True:
    guest = input(prompt)
    if guest == "quit":
        break
    else:
        guests += f"{guest}\n"
path.write_text(guests)
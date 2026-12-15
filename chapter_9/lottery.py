# Create a lottery system using random module.

from random import choice

series = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "a", "b", "c", "d", "e"]
# print("Any ticket matching the following 4 numbers or letters wins a prize.")
# for serial in range(0, 4):
#     winner = choice(series)
#     print(winner, end="")

my_ticket = ["0", "e", "5", "b"]
count = 0
while True:
    winner = []  
    count += 1   
    for serial in range(4):
        win = choice(series)
        winner.append(win)

    if winner == my_ticket:
        break

print(f"Winning ticket: {winner}")
print(f"It took {count} tries to win!")
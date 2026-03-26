""" Seats
    13 rows and 15 columns, numbered from the down left corner to the top right
    Let's calculate seats next to each other
"""
row = 13
column = 15
room = [[False]*column]*row

def find_seats(num):
    for i in range(row): 
        count = 0
        start_idx = 0
        for j in range(column):
            if not room[i][j]:
                if count == 0:
                    start_idx = j
                count += 1

                if count == num:
                    return i, start_idx
            else:
                count = 0
    return None
n = int(input("How many tickets do you need? "))
print(find_seats(n))

# Tic-Tac-Toe
# Eg. for input: O_X
#                _OO
#                X_X
table = [['_']*3]*3
line = input("Give the table: ")
n = 0
while line != '':
    table.pop(n)
    table.insert(n, list(line))
    line = input()
    n += 1

print('-----')
for r in table:
    print('|', end = '')
    for element in r:
        print(element, end='')
    print('|')
    print('-----')

# Rock, paper, scissors
import random
scores = [0]*2
game = ['r', 'p', 's']

def r_p_s(a, b):
    if a == b:
        return None
    elif a == 'r' and b == 'p' or a == 'p' and b == 's' or a == 's' and b == 'r':
        return a
    else:
        return b
    
player_1 = input("Rock(r), paper(p) or scissors (s)? Or would you like to finish the game? (f)\n")
while player_1 != 'f':
    player_2 = random.choice(game)
    winner = r_p_s(player_1, player_2)

    if winner is not None:
        if winner is player_1:
            scores[0] += 1
        else:
            scores[1] += 1
    player_1 = input()

if scores[0] > scores[1]:
    print(f"You won by {scores[0]} > {scores[1]} point(s).")
elif scores[0] < scores[1]:
    print(f"I won by {scores[0]} < {scores[1]} point(s).")
else:
    print(f"We have a tie with {scores[0]} = {scores[1]} point(s).")

    
    
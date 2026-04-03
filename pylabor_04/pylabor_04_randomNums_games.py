# N (max 100) random number which are distinct
import random
nums = []
for i in range(100):
    n = random.randint(0, 1000)
    if n not in nums:
        nums.append(n)

print(f"N: {len(nums)}")
for i in range(0, len(nums), 10):
    print(*nums[i:i+10])


# lottery simulation, 6 out of 45
lottery_numbers = []
for i in range(6):
    n = random.randint(1, 45)
    if n not in lottery_numbers:
        lottery_numbers.append(n)

lottery_numbers.sort()
print(f"Lottery numbers: {lottery_numbers}")

# Memory game with 18 pairs
num_of_cards = 36
table = []
for i in range(ord('A'), ord('A') + 18):
    table.append(chr(i))
    table.append(chr(i))

# shuffle
for i in range(len(table)):
    change = random.randint(0, 35)
    temp = table[i]
    n = table[change]
    table.remove(table[i])
    table.insert(i, n)
    table.remove(n)
    table.insert(change, temp)

for i in range(0, num_of_cards, 6):
    print(*table[i:i+6])

# Master mind
task = []
colors = ['r', 'g', 'p', 'y']              # Refers to red, green, purple and yellow
for i in range(4):
    task.append(random.choice(colors))
print(task)

line = input("Guess the four peaces: ")
gameover = False
while line != '' or gameover:
    t = line.split()
    b = 0
    f = 0
    if t == task:
        gameover = True
        print("You figured it out, you won!")
        break
    for i in range(4):
        if t[i] == task[i]:
            b += 1
        elif t[i] in task:
            f += 1
    print(f"{b*'b '} {f*'f '}")
    line = input()
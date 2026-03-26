""" Disclaimer: Since these are only a few task, I won't overproof it,
    it can be assumed how to use it, so now I won't add try and except blocks or anything else
    which would handle incorrect inputs. 
"""
# 1 Statistics about numbers
# Eg. for testing: 1 1 1 1 1 2 2 2 3 3 3, but you need to separate them by enter
db = [0] * 10
num = input("Give some numbers\n")
while num != '':
    if int(num) >= 1 and int(num) <= 10:
        db[int(num) - 1] += 1
    num = input()

for i in range(10):
    print(f"{i + 1}: {db[i]} db")

# 2 We receive a text, make it uppercase and then we count the statistics of the appearance of the letters in it
# Eg. for testing: To be or not to be: that is the question
letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
num_of_letters = [0]*26
text = input("Place your text here: ")
text = text.upper()
for i in text:
    if i in letters:
        num_of_letters[letters.index(i)] += 1

# stat
summa = 0
for i in num_of_letters:
    summa += i
stat = [0.0]*26
if summa != 0:
    for i in range(26):
        stat[i] += num_of_letters[i]/summa


for i in range(26):
    if num_of_letters[i] != 0:
        print(f"{letters[i]}: {num_of_letters[i]} db, {stat[i]:.1f}%")

# 3 Stat about numbers
# The most common number of the line and its stat.
# Eg. for testing: 1238971125432563125555535555665554325671231321555253555
text = input("Give a line of numbers! ")
nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
num_of_nums = [0]*10
for i in text:
    if int(i) in nums:
        num_of_nums[nums.index(int(i))] += 1
highest = max(num_of_nums)
all = sum(num_of_nums)
stat = highest/all
print(f"The most common number was: {num_of_nums.index(highest)}, and it is the {(stat*100):.1f}% of the numbers.")

# 4 mid-term stat
""" Eg. for testing: A 1 10 7
                     C 3 3 5
                     B 10 10 9
                     A 2 0 8
                     D 9 9 9
"""
line = input("Give the group letter and the scores of the 3 tasks (A 0 0 0): ")
results = [0]*4         # Beacause we know that we have 4 groups: A, B, C, D
groups = ['A', 'B', 'C', 'D']
while line != '':
    data = line.split(' ')
    group = data[0]
    task_1 = int(data[1])
    task_2 = int(data[2])
    task_3 = int(data[3])   # If it would be more than 3 tasks, I would use a cycle for this

    if task_1 >= 2 and task_2 >= 2 and task_3 >= 3 and (task_1 + task_2 + task_3) >= 12:
        results[groups.index(group)] += 1

    line = input()


for i in range(4):
    print(f"{groups[i]} {results[i]}")

# 5 Museum
""" Eg. for input: 1 7
                   3 5
                   6 56
                   2 3
                   7 88
                   5 25
                   4 7
                   1 6
"""
line = input("Give pairs of numbers: ")
daily_visitors = [0]*7
while line != '':
    data = line.split(' ')
    line = input()

    daily_visitors[int(data[0]) - 1] += int(data[1])
day = daily_visitors.index(min(daily_visitors)) + 1
print(f"The ordinal number of the day when there is the less visitors is: {day}")
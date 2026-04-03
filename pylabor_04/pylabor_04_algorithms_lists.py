# Torpedo
import random
table = []
for i in range(10):
    table.append(['_']*10)

dir = ['horizontal', 'vertical']
direction = random.choice(dir)    # 0 horizontal, 1 vertical
y = random.randint(0, 9)
x = random.randint(0, 5)

print(f"Direction: {direction} \n x: {x} \n y: {y}")

for i in range(x, x+4):
    if direction == 'horizontal':
        table[y][i] = '#'
    else:
        table[i][y] = '#'

for i in range(10):
    for j in range(10):
        print(table[i][j], end = ' ')
    print()

# motorway
line = input("hour:minute speed: ")
incorrect_data = 0
speed = [0]*24
while line != '':
    try:
        time, sp = line.split(' ')
        hour, minute = time.split(':')
        hour = int(hour)
        minute = int(minute)
        v = int(sp)

        if hour < 0 or hour > 23 or minute < 0 or minute > 59 or v < 0:
            raise ValueError

        if speed[hour] < v:
            speed[hour] = v

    except ValueError:
        incorrect_data += 1

    line = input()


for i in range(24):
    if speed[i] != 0:
        print(f"{i}:00-{i}:59 -> {speed[i]} km/h")
print(f"{incorrect_data} incorrect data had been received.")

# motorway 2
"""
Over 140 km/h: 30 000 HUF fine
Over 180 km/h: 100 000 HUF fine
"""
line = input("hour:minute speed: ")
incorrect_data = 0
speed = [0]*24
while line != '':
    try:
        time, sp = line.split(' ')
        hour, minute = time.split(':')
        hour = int(hour)
        minute = int(minute)
        v = int(sp)

        if hour < 0 or hour > 23 or minute < 0 or minute > 59 or v < 0:
            raise ValueError

        if v > 180:
            speed[hour] += 100000
        elif v > 140:
            speed[hour] += 30000
        
    except ValueError:
        continue
    line = input()

for i in range(24):
    if speed[i] != 0:
        print(f"{i}:00-{i}:59, fine: {speed[i]} Ft")
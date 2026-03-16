import math
"""
From A0 to A6, let's print out the size of the papers.
"""
length = math.sqrt(1000000*math.sqrt(2)) # mm
width = length//math.sqrt(2)

sizes = []
for i in range(6):
    if width > length:
        sizes.append([length, width])
        width //= 2
    else:
        sizes.append([width, length])
        length //= 2
        

for i in range(6):
    print(f"A{i}: {sizes[i][0]} x {sizes[i][1]} mm\n")


# Sorozat növekvő lépésekkel
print("Adj meg két pozitív egész számot szóközzel elválasztva: ")
line = input()
nums = line.split(" ")
a = int(nums[0])
b = int(nums[1])

if a > b:
    t = a
    a = b
    b = t
i = 1
while a < b:
    print(a)
    a += i
    i += 1

# Szögek
print("Add meg a szögeket fokban!\n" \
    "alfa: ")
alfa = float(input())
print("beta: ")
beta = float(input())

if alfa > beta:
    temp = alfa
    alfa = beta
    beta = temp

print("##########")

for i in range(int(alfa), int(beta) + 1):
    print(f"{i} C, ({(round((i*3.14/180), 2))})")

# Csökkenő sorozat
print("Adj meg két pozitív számot szóközzel elválasztva: ")
line = input()
nums = line.split(" ")
a = float(nums[0])
b = float(nums[1])

if a > b:
    t = a
    a = b
    b = t

while b > a:
    print(round(b, 1))
    b -= a

# Egyre több
print("Adj meg egy pozitív egész számot! ")
try:
    n = int(input())
except:
    print("Nem a paramétereknek megfelelő értéket adtál meg.")

a = 1
for i in range(1, n+1):
    for j in range(i):
        print(a, end = "\t")
        a += 1
    print()
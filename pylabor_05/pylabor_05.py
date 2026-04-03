# 1 Prímtényezős felbontás
n = int(input("Melyik számot? "))
oszto = 2
while n != 1:
    if n % oszto == 0:
        print(f"{n:5}|{oszto}")
        n = int(n/oszto)
    else: oszto += 1
print(f"{n:5}|")    

# 2 Fisher-Yates keverés
import random
n = 10
numbers = list(range(1, n))

for i in range(0, len(numbers) - 1):
    j = random.randint(i, len(numbers)-1)
    temp = numbers[i]
    numbers[i] = numbers[j]
    numbers[j] = temp
    print(numbers)

# 3 Útiterv
n = int(input("Távolságok száma:"))
distances = []
d = float(input())
for i in range(n - 1):
    distances.append(d)
    d = float(input())
distances.append(d)

print(distances)
d = 0
for i in distances:
    if d + i > 150:
        print("szünet.\n", i, "km, ", end='')
        d = 0
    else: 
        print(i, "km, ", end='')
        d += i
print("vége.")


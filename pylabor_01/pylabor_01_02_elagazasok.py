# positive, negative, zero
"""
n = float(input())
if n < 0:
    print("negative")
elif n > 0:
    print("positive")
else:
    print("zero")

# integer or not
if isinstance(n, int):
    print("The number is an integer.")
else:
    print("The number is not an integer.")
"""

# Turi 1 db 500, 2. 450, 3., 4.,.... 400
"""
print("Hány darabot vettél? ")
t_shirt = int(input())

if t_shirt > 2:
    price = 500 + 450 + (t_shirt - 2)*400
elif t_shirt == 2:
    price = 500 + 450
elif t_shirt == 1:
    price = 500
else: 
    price = 0


print(f"The price is {price} Ft.")
"""

# Ciklusok
"""
num = 1
while num <= 20:
    print(num)
    num += 1
"""

# Négyzetszámok
"""
print("Kérek egy egész számot: ")
n = int(input())
num = 1
while num <= n and num*num < n:
    print(num*num)
    num += 1
"""
# Gömbök
"""
num = 10
while num < 1000000:
    print(pow(num, 3)*3.14)
    num += 10
"""
# Hatványozó program
"""
print("Mi az alap? ")
a = float(input())
print("Mi a kitevő? ")
n = int(input())

i = 1
hatvany = 1
while i <= n:
    hatvany *= a
    i += 1

print(hatvany)
"""

# Sorozat n-edik eleme

# x_i = 2*x_i_1 + 5, x_0 = 2
"""
print("Hányadik elemet szeretnéd tudni: ")
n = int(input())
x_n = 2
i = 0

while i < n:
    x_n = x_n*2 + 5
    i += 1
print(x_n)

"""
# Összetett vezérlési szerkezetek
# Osztók, egy szám összes osztója
"""
print("Adj meg egy pozitív, egész számot: ")
n = int(input())

for i in range(1, n+1):
    if n % i == 0:
        print(i)
"""
# Összes négyjegyű szám 4, 5, 6 számjegyekből
a = [4, 5, 6]
n = []
for i in range(3):
    for j in range(3):
        for k in range(3):
            for l in range(3):
                n.append(a[i]*1000 + a[j]*100 + a[k]*10 + a[l])    

print(n)

# Buszjegyek
import math
number_of_tickets = int(math.factorial(9)/(math.factorial(3)*math.factorial(6)))
"""
buszjegyek = [[1, 2, 3,
               4, 5, 6,
               7, 8, 9]*number_of_tickets]
holes = [[0, 0, 0,
          0, 0, 0,
          0, 0, 0]*number_of_tickets]
"""
idx = []
for i in range(9):
    for j in range(9):
        for k in range(9):
            if i >= j or i >= k or j >= k:
                continue
            else: 
                idx.append([i, j, k])
buszjegyek = []
for i in range(number_of_tickets):
    buszjegyek.append([1, 2, 3, 4, 5, 6, 7, 8, 9])

for i in range(len(buszjegyek)):
    for j in range(3):
        buszjegyek[i][idx[i][j]] = 0

for ticket in buszjegyek:
    for i in range(0, len(ticket), 3):
        print(*ticket[i:i+3])
    print()

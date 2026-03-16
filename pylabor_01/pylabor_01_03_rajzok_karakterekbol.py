# Négyzet
print("Adj meg egy pozitív, egész számot! ")
n = int(input())

# Kitöltött
for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()
print("######################")
# Keret
for i in range(n):
    for j in range(n):
        if i == 0 or i == (n-1) or j == 0 or j == (n-1):
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()    

print("#######################")
# Átló
for i in range(n):
    for j in range(n):
        if i == 0 or i == (n-1) or j == 0 or j == (n-1) or i == j:
            print("*", end = " ")
        else:
            print(" ", end = " ")
    print()   

# Téglalapok
print("m, n, a, b, k = ?")
line = input()
adatok = line.split(", ")
m = int(adatok[0])
n = int(adatok[1])
a = int(adatok[2])
b = int(adatok[3])
k = int(adatok[4])



for i in range(n):
    for j in range(b):
        for l in range(m):
            for p in range(a):
                print("o", end = '')
            for q in range(k):
                print(" ", end = "")
        print()
    for q in range(k):
        print()
    
# Csúcsán álló háromszög
print("Adj egy pozitív, egész számot! ")
n = int(input())
k = 1
for i in range((n + n - 1), 0, -2):
    for j in range(i):
        print("o", end = "")
    print()
    print(" "*k, end = "")
    k += 1

# B variáns
print("Adj egy pozitív, egész számot! ")
n = int(input())

for i in range(1, n):
    print(" "*(n - i) + "o"*i)
for i in range(n, 0, -1):
    print(" "*(n - i) + "o"*i)

# Paralelogramma
print("Szélesség: ")
w = int(input())
print("Magasság: ")
h = int(input())

for i in range(h, 0, -1):
    print(i*" " + w*"o")


# Derékszögű háromszög
print("Adj egy pozitív, egész számot! ")
n = int(input())

for i in range(n):
    print(i*" " + (n-i)*"o")

# Háztető
print("Adj egy pozitív, egész számot! ")
n = int(input())

for i in range(n):
    print((n - i)*" " + "#" + 2*i*" " + "#")

# Szakasz
print("Adj meg 2 egész számot: ")
print("m: ")
int(input())
print("n: ")
int(input())

for i in range(n + 1):
    print(i*m*" " + m*"x")

# Két párhuzamos n hosszú ferde vonal
for i in range(n + 1):
    print(i*" " + "#" + (n - 1)*" " + "#")

# Sakktábla
for i in range(4):
    for j in range(2):
        for k in range(4):
            print(2*"x", end = "")
            print(2*" ", end = "")
        print()
    for j in range(2):
        for k in range(4):
            print(2*" ", end = "")
            print(2*"x", end = "")
        print()

# Négyzet rajzolása (inkább téglalap)
# Korábbi n változót felhasználva
print("+" + n*"-" + "+")
for i in range(n):
    print("|" + n*" " + "|")
print("+" + n*"-" + "+")

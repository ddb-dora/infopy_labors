# Derékszögű háromszög rajzolása
print("Adj meg egy pozitív, egész számot!")
try:
    n = int(input())
except:
    print("Nem a paramétereknek megfelelő számot adtál.")

print("n méretű derékszögű háromszög: ")
for i in range(n):
    print((n-i)*" " + "/" + i*" " + "|")
print(" " + n*"-" + "+")

# Gyémánt rajzolás az előző n érték alapján
print("nxn-es gyémánt: ")
for i in range(n):
    print((n - 1 - i)*" " + "/" + 2*i*" " + "\\")

for i in range(n):
    print(i*" " + "\\" + (n-1-i)*2*" " + "/")

# Szorzótábla fejléccel, továbbra is n-re alapozva, de max 16*16-ost feltételezve
print("Szorzótábla: ")
print("    |", end = "")
for i in range(1, n+1):
    print(f"{i:4}", end = "")
print()
print("  --+" + "----"*n)

for i in range(1, n+1):
    print(f"{i:4}|", end = "")
    for j in range(1, n+1):
        print(f"{i*j:4}", end = "")
    print()
print()

# nxn-es táblázatban 1-től n^2-ig írja ki a számokat
print("nxn-es alakban 1-től n^2-ig számok: ")
count = 0
for i in range(1, n*n + 1):
    if count < n:
        print(f"{i:4}", end = "")
        count += 1
    else: 
        print(f"\n{i:4}", end = "")
        count = 1
print()
# Sin fv kirajzolása elforgatva, hogy csak 1 ciklus legyen
import math
print("Sin fv 90 fokkal elforgatva: ")
for i in range(0, 360, 20):
    fv = int((math.sin(math.radians(i)) + 1)*20)
    print(" "*fv + "X")
          
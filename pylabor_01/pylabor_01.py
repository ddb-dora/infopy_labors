# Hello world 
#print("Hello, world!")

# Név bekérés és üdvözlés
"""print("Mi a neved? ")
nev = input()
print("Hello " + nev + "!")
"""
 
# Pénzezés
"""print("Add meg, miből mennyi van a kasszában: ")
value = [100, 200, 500]
kassza = [0, 0, 0]

for i in range(3):
    print(value[i], "-as: ")
    kassza[i] = int(input())

osszeg = 0
for i in range(3):
    osszeg  += kassza[i]*value[i]

print(f"Összesen", osszeg, "Ft van a kasszában.")
"""
# Celsius-Fahrenheit
"""
def celsius_to_fahrenheit(value):
    return value*1.8 + 32

def fahrenheit_to_celsius(value):
    return (value - 32) / 1.8

print("Add meg a hőmérsékletet Celsiusban! ")
celsius = float(input())
print(celsius_to_fahrenheit(celsius), "F")

print("Add meg a hőmérsékletet Fahrenheit-ben! ")
fahren = float(input())
print(fahrenheit_to_celsius(fahren), "C")
"""

# Időtartam
"""
def idopont_beker():
    print("Mi az időpont? ")
    line = input()
    i = 0
    return line.split(" ")
    

def idopont_to_mp(ido):
    mp = 0
    for i in range(3):
        mp += int(ido[i])*pow(60, 2-i)
    return mp

begin = idopont_beker()
end = idopont_beker()

begin_mp = idopont_to_mp(begin)
end_mp = idopont_to_mp(end)

diff = end_mp - begin_mp
print(diff, "mp telt el a két időpont között.")
"""

# Háromszög
import math
print("Add meg a háromszög pontjait x,y x,y x,y alakban: ")
line = input()

koords = []

for p in line.split(" "):
    x, y = map(float, p.split(","))
    koords.append((x,y))
# Oldalak
a = math.sqrt(pow((koords[0][0] - koords[1][0]),2) + pow((koords[0][1] - koords[1][1]), 2))
b = math.sqrt(pow((koords[0][0] - koords[2][0]), 2) + pow((koords[0][1] - koords[2][1]), 2))
c = math.sqrt(pow((koords[1][0] - koords[2][0]), 2) + pow((koords[1][1] - koords[2][1]), 2))

# Szögek koszinusz tétel alapján az oldalakból
alfa = round(180 - (180/3.14)*(math.acos((a**2 - b**2 - c**2)/(2*c*b))), 4)
beta = round(180 - (180/3.14)*(math.acos((b**2 - a**2 - c**2)/(2*a*c))), 4)
gamma = round((180/3.14)*(math.acos((c**2 - a**2 - b**2)/(2*a*b))), 4)

# Magasságok
m_a = round(math.sin(beta)*c, 4)
m_b = round(math.sin(alfa)*c, 4)
m_c = round(math.sin(beta)*a, 4)

# a. Kerület
K = a + b + c
# b. Terület
T = a*m_a/2

print(f"Kerület: {K} cm\n",
      f"Terület: {T} cm2\n",
      f"Szögek: {alfa}°, {beta}°, {gamma}°\n",
      f"Magasságok: {m_a} cm, {m_b} cm, {m_c} cm\n")





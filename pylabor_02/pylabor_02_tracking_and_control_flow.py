# Infopy 2nd labor, sorry for the Hungarian texts while I am trying to keep commenting in English.
# Strings with special caracters

import math

print("A print(\'hello\') kiírja, hogy \"hello\",\n" \
      "és kezd egy új sort.")

print("A \"\\t\" karaktert tabulátornak nevezzük.\n" \
      "A következő 8-cal osztható sorszámú oszlopra lehet ugrani vele.")

# Paint the tunk, 1 bottle of paint is enough for 2 m^2
"""
try: 
    height = float(input("What is the height of the tank? "))
    d = float(input("How wide is the diameter of the tank? "))
except:
    print("You did not gave a number as input.")

top_and_bottom = 2 * (d/2) ** 2 * math.pi
side = height * d * math.pi
A = side + top_and_bottom
box_of_paint = A/2
print(f"{box_of_paint:.6f} boxes of paint is required. ") # Normally it should be rounded up, since we can only by integer amount of box.
"""
# Length of section
"""
x1 = float(input("x1: "))
y1 = float(input("y1: "))
x2 = float(input("x2: "))
y2 = float(input("y2: "))

e = math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
print(f"The length of the line is {e:.4}.")
"""
# Quadratic equation
"""
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
D = b ** 2 - 4 * a * c

if a == 0:
    if b != 0:
        x1 = x2 = -1 * c / b
        print(f"x1 = {x1}, x2 = {x2}")
        print("There is no solution.")
elif D >= 0:
    x1 = ((-1)*b + math.sqrt(b**2 - 4 * a * c))/(2 * a)
    x2 = ((-1)*b - math.sqrt(b**2 - 4 * a * c))/(2 * a)
    print(f"x1 = {x1}, x2 = {x2}")
else:
    print("There is no solution.")
"""
# Aritmetic sequence, now, with integers
"""
d = int(input("Give integers for the following parameters. " \
              "How much is the difference: "))
a1 = int(input("Lower limit: "))
an = int(input("Upper limit: "))

if a1 > an:
    temp = a1
    a1 = an
    an = temp

for i in range(a1, an, d):
    print(f"{i} ")
"""
# 
n = 1
while n <= 10:
    print(n, end=" ")     # nem kezd új sort
    n += 1
print(".")
# 1 Ikerprím kereséshez prím ellenőrző
def prim(n):
    for i in range(2, n):
        if n % i == 0: return False
    return True

# 1 Ikerprím, n és n+2 is prím. Megkeresi az n-edik ikerprímet
def ikerprim(n):
    i = 0
    num = 1
    ikerprimek = []
    while i < n:
        num += 2
        if prim(num) and prim(num + 2):
           ikerprimek.append([num, num + 2])
           i += 1  
    return ikerprimek

# 2 Labirintus játék
import os
kiindulas = [
    "XXXXXX XXX",
    "X*   X   X",
    "XXXX XXX X",
    "X        X",
    "X XXXX XXX",
    "X X    X*X",
    "X XX*X X X",
    "X@ XXX X X",
    "X   *X   X",
    "XXXXXXXXXX",
]
def create_table(kiindulas):
    table = []
    for sor in kiindulas:
        table.append(list(sor))    
    return table

# Pálya kirajzolása
def draw_table(table):
    for i in range(10):
        for j in range(10):
            print(table[i][j], end='')
        print()

# Kincsek száma
def treasure_counter(table):
    db = 0
    for i in range(10):
        for j in range(10):
            if table[i][j] == '*': db += 1
    return db

# Játékos mozgatása
def get_player(table):
    for i in range(10):
        for j in range(10):
            if table[i][j] == '@': 
                return [i, j]
    
def move(table):
    pos = get_player(table)
    x = pos[1]
    y = pos[0]
        
    while treasure_counter(table) != 0:
        print("                                \n",
            "################################\n",
            "                                \n")
        irany = input("Merre? (A, S, D, W)\n")
        if irany == "": break
        
        ujx = x
        ujy = y
        print(f"x: {x}, y: {y}")
                
        if irany == 'A':
            ujx -= 1
        elif irany == 'S':
            ujy += 1
        elif irany == 'D':
            ujx += 1
        elif irany == 'W':
            ujy -= 1
        
        if table[ujy][ujx] == 'X': print("Nem lehet arra menni.")
        else:
            table[ujy][ujx] = '@'
            table[y][x] = ' '
            x, y = ujx, ujy
      
        print("Treasures remained: ", treasure_counter(table))
        draw_table(table)
    print("You have collected all the treasures.")

    

def main():
    # 1 60. ikerprím pár megtalálása
    # prim_pairs = ikerprim(60)
    # print(prim_pairs[59])
    
    # 10x10 
    table = create_table(kiindulas)
            
    draw_table(table)
    print("Number of treasures: ", treasure_counter(table))
    move(table)
    
main()
    
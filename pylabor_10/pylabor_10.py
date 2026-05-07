"""
Elég lenne egyetlen beolvas függvényt használni, azért van újraírva minden esetben, hogy 
segítse a gyakorlást és rögzüljön, hogy hogyan kell egy ilyen függvényt megadni.
"""

import locale

locale.setlocale(locale.LC_COLLATE, 'hu_HU')

# 1 Szavak beolvasása és szűrése
def betoltes(fajlnev):
    f = open(fajlnev, "rt", encoding="utf-8")
    szavak = []
    for sor in f:
        sor = sor.rstrip("\n")
        szavak.append(sor)

    f.close()
    
    szavak.sort(key=locale.strxfrm)
    return szavak
    
def mentes(fajlnev, szavak):
    kbetus = []
    for szo in szavak:
        if szo[0] == ('k' or 'K'):
            kbetus.append(szo)
    
    f = open(fajlnev, "wt", encoding="utf-8")
    for i in range(len(kbetus)):
        f.write(f"{kbetus[i]}\n")
    f.close()
    
# 2 Metróvonalak
import sys

def file_to_list(fajlnev):
    megallok = []
    f = open(fajlnev, 'rt', encoding="utf-8")
    for m in f:
        m = m.rstrip('\n')
        megallok.append(m)
    f.close()
    return megallok

def atszallas(f1, f2):
    line1 = file_to_list(f1)
    line2 = file_to_list(f2)
    
    for m in line1:
        if m in line2: return m
    return None

# 3 
def beolvas_zh(fajlnev):
    pontszamok = []
   
    with open(fajlnev, encoding="utf-8") as f:
        for sor in f:
            try:
                sor = int(sor)
                pontszamok.append(sor)
            except ValueError:
                pass
    
    return list(pontszamok)

# pontok: 0-10
def stat(pontszamok):
    letszam = [0]*(10 + 1)    # Pontszámokkal indexelt lista, ami az egyes pontokat elért zh-k számát tartalmazza
    for i in range(len(pontszamok)):
        letszam[pontszamok[i]] += 1
    return letszam

def stat_kiir(pontszam_letszam):
    atment = 0
    ossz = 0
    for i in range(0, 10 + 1):
        print(f"{pontszam_letszam[i]:2} db {i} pontos")
        ossz += pontszam_letszam[i]
        if i >= 4: atment += pontszam_letszam[i]
        
        
    stat = atment/ossz
        
    print(f"Átment: {atment} fő, {stat*100:.02f}%")
    
# 5 Szám-e?
def szam_e(szoveg):
    try:
        int(szoveg)
        return True
    except ValueError:
        return False

# 6 Korábbi módosítás
# 7 Dolgozatok
class ZHeredmény:
    def __init__(self, nev, neptun, pont):
        self.nev = nev
        self.neptun = neptun
        self.pont = pont
        
    def __repr__(self):
        return f"Név: {self.nev:20}, Neptun: {self.neptun:6}, Pontszám: {self.pont:2} \n"
        
def beolvas_zheredmeny(fajlnev):
    adatok = []
    with open(fajlnev, encoding='utf-8') as f:
        for sor in f:
            try:
                neptun, nev, pont = sor.split(':')
                pont = int(pont)
                adatok.append(ZHeredmény(nev, neptun, pont))
            except ValueError:
                pass
    return adatok

# 8 diagram
import matplotlib.pyplot as plt

def stat2(pontok):
    stat = [0]*(40 + 1)
    for i in range(len(pontok)):
        stat[pontok[i]] += 1
    return stat
        
    
def main():
    # 1 
    szavak_50 = betoltes("szavak_50.txt")
    
    print(szavak_50)
    print(len(szavak_50))
    
    mentes("szavak_kbetus.txt", szavak_50)
    
    # 2 
    megallok_m1 = file_to_list("m1.txt")
    print(megallok_m1)
    
    print(atszallas("m1.txt", "m2.txt"))    # Deák Ferenc tér
    print(atszallas("m1.txt", "m4.txt"))    # None
    
    # Parancssorossá tétel
    """
    if len(sys.argv) != 3:
        print("Használat pl: python metro.py m1.txt m2.txt")
        return
    
    file1 = sys.argv[1]
    file2 = sys.argv[2]
    
    atszallo = atszallas(file1, file2)
    if atszallo is None:
        print("Nincs átszállási lehetőség.")
    else:
        print("Átszállási lehetőség itt: ", atszallo)
    """    
    # 3 
    pontok = beolvas_zh("kzh_pontszam.txt")
    print(pontok)
    pontok_letszam = stat(pontok)
    print(pontok_letszam)
    
    stat_kiir(pontok_letszam)
    
    # 4
    s = input("írj be egy számot: ")
    print("Szám volt: " if szam_e(s) else "Nem szám.")
    
    # 7
    eredmenyek = beolvas_zheredmeny("zheredmeny.txt")
    print(eredmenyek)
    
    eredmenyek2 = list(eredmenyek)
    
    print(eredmenyek is eredmenyek2)         # False
    print(eredmenyek[0] is eredmenyek2[0])   # True
    eredmenyek[0].pont = 27
    print(eredmenyek2[0].pont)    # 27
    
    eredmenyek.sort(key= lambda x: x.nev)
    eredmenyek2.sort(key=lambda x: x.pont)
    
    print(eredmenyek)
    print(eredmenyek2)
    
    
    pontszamok = []
    for e in eredmenyek:
        pontszamok.append(e.pont)
    
    letszam = stat2(pontszamok)
    pontok = []
    for p in range(len(letszam)):
        pontok.append(p)
        
    for i in range(len(stat2(pontok)), len(pontok)):
        letszam.append(0)
    
    print(pontok)
    print(letszam)
    print(len(letszam))
    
    plt.bar(pontok, letszam)
    plt.xlabel("Pontok")
    plt.ylabel("Létszám")
    plt.title("ZH eredmények")
    plt.show()
    
    
main()

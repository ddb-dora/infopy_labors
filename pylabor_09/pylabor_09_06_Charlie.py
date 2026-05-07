import sys

class Fagyi:
    def __init__(self, iz, gombocok_szama):
        self.iz = iz
        self.gombocok_szama = gombocok_szama
        
    
def get_fagyi(fagyik, iz):
    for v in fagyik:
        if v.iz == iz: return v
        
    return None

def keszlet_ellenorzes(fagylaltok, kereslet):
    for k in fagylaltok:
        if k.iz == kereslet:
            if k.gombocok_szama == 0:
                return "Volt, de elfogyott."
            else:
                k.gombocok_szama -= 1
                return "Sikeres."
        
    return "Nem is volt!"

def vasarlas(fagylaltok):
    kereslet = input("Milyen ízűt szeretnél? ")

    while kereslet != '':
        print(keszlet_ellenorzes(fagylaltok, kereslet))
        kereslet = input("Milyen ízűt szeretnél? ")

def print_kinalat():
    print("pisztácia\n", 
          "vanília\n",
          "tutti-frutti\n",
          "karamell\n",
          "rumos dió\n",
          "kávé")

def main():
    fagylaltok = [Fagyi("pisztácia", 0), 
                  Fagyi("vanília", 3), 
                  Fagyi("tutti-frutti", 8), 
                  Fagyi("karamell", 4),
                  Fagyi("rumos dió", 5), 
                  Fagyi("kávé", 9)]
    
    print_kinalat()
    vasarlas(fagylaltok)
    
main()
    
    
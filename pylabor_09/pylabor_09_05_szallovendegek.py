class Vendeg:
    def __init__(self, nev, szobaszam):
        self.nev = nev
        self.szobaszam = szobaszam
    

def hanyadikon_lakik(v):
    return v.szobaszam // 100

def foglalt_szoba(vendegek, v_nev):
    for v in vendegek:
        if v.nev == v_nev: return v
        
    return None

def get_lakok_szama(vendegek):
    lakok_szama = [0, 0, 0, 0, 0, 0, 0, 0]
    for v in vendegek:
        lakok_szama[v.szobaszam // 100] += 1
        
    return lakok_szama

def legzsufoltabb_szint(vendegek):
    max_szint = 0
    max_lakok = 0
    lakok = list(get_lakok_szama(vendegek))
    for i in range(len(lakok)):
        if lakok[i] >= max_lakok: 
            max_szint = i
            max_lakok = lakok[i]
    
    return max_szint
        

def main():
    vend = []
    vend.append(Vendeg("Dia Dóra", 712))
    vend.append(Vendeg("Elektro M Ágnes", 713))
    vend.append(Vendeg("Érték Elek", 506))
        
        
    v = foglalt_szoba(vend, "Dia Dóra")
    print("Vendég szobája:", v.szobaszam)
    print("Hányadikon:", hanyadikon_lakik(v))
    
    print("Betöltöttség:", get_lakok_szama(vend))
    
    print("Legzsúfoltabb:", legzsufoltabb_szint(vend))
    
main()




    
    
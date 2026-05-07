# Date
class Ido:
    def __init__(self, ora, perc):
        self.ora = ora
        self.perc = perc
        
def ido_kiir(i):
    print(f"{i.ora:2}:{i.perc:02}")
 
def ido_hozzaad(i, p):
    percek = i.ora * 60 + i.perc
    percek += p
    
    p_uj = percek % 60
    o_uj = (percek - p_uj) // 60
    
    if o_uj >= 24: o_uj = o_uj % 24
    
    return Ido(o_uj, p_uj)
              
def ido_eltelt(i1, i2):
    return (i2.ora - i1.ora) * 60 + (i2.perc - i1.perc)

def ido_kivon(i, p):
    ido_uj = i.ora * 60 + i.perc
    ido_uj -= p
    p_uj = ido_uj % 60
    o_uj = (ido_uj - p_uj) // 60
    
    i.ora = o_uj % 24
    i.perc = p_uj
    return i

def main():
    i = Ido(22, 2)
    ido_kiir(i) # 22:02
    i = ido_hozzaad(i, 40)
    ido_kiir(i) # 22:42
    i = ido_hozzaad(i, 20)
    ido_kiir(i) # 23:02
    i = ido_hozzaad(i, 60)
    ido_kiir(i) #  0:02
 
    print(ido_eltelt(Ido(20, 00), Ido(14, 30)))
 
    i = Ido(0, 2)
    ido_kiir(i) #  0:02
    i = ido_kivon(i, 60)
    ido_kiir(i) # 23:02
    i = ido_kivon(i, 20)
    ido_kiir(i) # 22:42
    i = ido_kivon(i, 40)
    ido_kiir(i) # 22:02
 
 
main()
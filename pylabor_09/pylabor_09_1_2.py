class Datum:
    def __init__(self, ev, honap, nap):
        self.ev = ev
        self.honap = honap
        self.nap = nap
        
    def __str__(self):
        return f"{self.ev}. {self.honap:02}. {self.nap}."
     
class Versenyzo:
    def __init__(self, nev, szuletes, helyezes):
        self.nev = nev
        self.szuletes = szuletes
        self.helyezes = helyezes
 
    def __str__(self):
        return f"Név: {self.nev}\n Születési dátum: {self.szuletes}\n Helyezés: {self.helyezes}"
    
def main():
    versenyzok = [
        Versenyzo("Am Erika", Datum(1994, 5, 6), 1),
        Versenyzo("Break Elek", Datum(2001, 9, 30), 3),
        Versenyzo("Dil Emma", Datum(1998, 8, 25), 2),
        Versenyzo("Kasza Blanka", Datum(1989, 6, 10), 5),
        Versenyzo("Reset Elek", Datum(2001, 4, 5), 4),
    ];
 
    # 0-s versenyző neve
    print("0-s versenyző neve: ", versenyzok[0].nev)
    
    # 2-es versenyző helyezése
    print("2-es versenyző helyezése: ", versenyzok[2].helyezes)
    
    # 4-es versenyző születési dátuma (írd meg a datum_str függvényt!)
    print("4-es versenyző születési dátuma: ", versenyzok[4].szuletes)
    
    # 1-es versenyző nevének kezdőbetűje
    print("1-es versenyző nevének kezdőbetűje:", versenyzok[1].nev[0])
    
    # az 1-es versenyző dobogós-e? igen/nem
    print("1-es versenyző dobogós? ", end=" ")
    if versenyzok[1].helyezes <= 3:
        print("Igen")
    else: print("Nem")
    
    # az 4-es versenyző gyorsabb-e, mint a 3-as versenyző?
    print("A 4-es versenyző gyorsabb-e, mint a 3-as versenyző? ", end='')
    if versenyzok[4].helyezes < versenyzok[3].helyezes: print("Igen")
    else: print("Nem")
    
    # az 1-es versenyző ugyanabban az évben született-e, mint a 2-es?
    if versenyzok[1].szuletes.ev == versenyzok[2].szuletes.ev: 
        print("Az 1-es versenyző ugyanabban az évben született, mint a 2-es.")
    else:
        print("Az 1-es versenyző NEM ugyanabban az évben született, mint a 2-es.")
    
    # egészítsd ki a versenyzo_str() függvényt, és írd ki az 1-es versenyző adatait
    print("1-es versenyző adatai: ", versenyzok[1])
    
    # végül listázd ki az összes versenyzőt sorszámozva, összes adatukkal.
    print(f"id\t név\t születési dátum\t helyezés")
    cnt = 0
    for v in versenyzok:
        print(f"{cnt}\t {v.nev}\t {v.szuletes}\t {v.helyezes}")
        cnt += 1
main()
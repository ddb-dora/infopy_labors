def main():
    a = 1
    choice = 0
    while(choice != 9):
        if choice == 0: a = 1
        elif choice == 1: a += 1
        elif choice == 2: a *= (-1)
        elif choice == 3: a *= 2
        
        print(a)
        print("0. Alapertek visszaallitasa (a = 1)",
            "1. Hozzaad 1-et",
            "2. Megforditja az elojelet",
            "3. Szorozza 2-vel",
            "9. Kilepes",
            sep="\n")
        choice = int(input())
    
    
main()
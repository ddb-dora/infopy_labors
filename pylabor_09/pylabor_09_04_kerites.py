import math

class Pont:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
def tav(p1, p2):
    return math.sqrt(math.pow(p2.x - p1.x, 2) + math.pow(p2.y - p1.y, 2))

def egyenlo(p1, p2):
    return p1.x == p2.x and p1.y == p2.y

def beolvas():
    line = input("x, y = ")
    p_x, p_y= line.split(", ")
    
    return Pont(float(p_x), float(p_y))

def kerites_hossza():
    p1 = beolvas()
    p2 = beolvas()
    p3 = beolvas()
    p4 = beolvas()
    
    hossz = tav(p1, p2) + tav(p2, p3) + tav(p3, p4) + tav(p4, p1)
    print(f"{hossz:.2f}")
    
def main():
    kerites_hossza()
    
main()
    
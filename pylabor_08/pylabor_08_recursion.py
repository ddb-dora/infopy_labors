# 1 Factorial
def factorial(n):
    if n == 0: return 1
    else:
        return n * factorial(n - 1)

# 2 Fractal
import turtle
def fractal(h, n):
    """ Creates a fractal 

    Args:
        h (int): length
        n (int): complexity of the drawing
    """
    if n == 0: 
        turtle.forward(h)
    else:
        fractal(h/3, n - 1)
        turtle.left(60)
        fractal(h/3, n - 1)
        turtle.right(120)
        fractal(h/3, n - 1)
        turtle.left(60)
        fractal(h/3, n - 1)

# 3 Snowflake
def snowflake(length, complexity):
    for i in range(3):
        fractal(length, complexity)
        turtle.right(120)

# 4 Aritmetic serie
def i_of_aritmetic(a, d, i):
    """

    Args:
        a (int): first element of the serie
        d (int): difference between every 2 elements
        i (int): the value of the element which we want to know
    """
    if i == 0: return a
    else:
        return i_of_aritmetic(a, d, i - 1) + d

# 5 exponentiation
def expon(a, n):
    if n == 0: return 1
    elif n % 2 == 0:
        return expon(a*a, n//2)
    else:
        return a * expon(a, n - 1)
    
# 6 Numeral system calculator
def decimal_to_n(a, n):
    if a < n: print(a % n, end='')
    else:
        decimal_to_n(a // n, n)
        print(a % n, end='')
        
# 7 Brake a large number into visible portions
def brake_3(n):
    if n < 1000: print(n, end=' ')
    else:
        brake_3(n // 1000)
        print(f"{n % 1000:03}", end=' ')

def main():
    
    # 1
    #for i in range(10 + 1):    
    #    print(f"{i}! = ", factorial(i))
 
    # 2 
    #turtle.speed(0)
    #fractal(200, 4)
    
    # 3 
    #snowflake(200, 3)
    
    # 4
    #for j in range(10):
    #    print(f"{j + 1}. element is: {i_of_aritmetic(2, 10, j)}")
    
    # 5 quick exponatiation
    #for k in range(16):
    #    print(f"{k}. exp: {expon(2, k)}")
    
    # 6
    #decimal_to_n(6, 2)
    
    # 7
    brake_3(16077216)
    
main()
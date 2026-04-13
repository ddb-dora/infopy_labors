# 1. sign of a number
def is_sign_equal(a, b):
    return (a < 0 and b < 0) or (a >= 0 and b >= 0)

a = 2
b = 2
print(is_sign_equal(a, b))

# 2. Leap year decider
def is_leap_year(n):
    if n > 0 and n % 4 == 0:
        if n % 100 == 0 and not (n % 400 == 0): 
            return False
        return True
    return False

print(is_leap_year(300))        # False
print(is_leap_year(400))        # True
print(is_leap_year(113))        # False
print(is_leap_year(212))        # True
print(is_leap_year(2000))       # True

# 3. Armstrong-numbers
def number_of_digits(n):
    db = 0
    while n >= 1:
        n //= 10
        db += 1
    return db

print(number_of_digits(10))

def int_to_the_power(a, n):
    p = 1
    if n == 0: return p
    elif n > 0:
        for i in range(n):
            p *= a
        return p
    else:
        b = 1
        for i in range((-1)*n):
            b *= a
        return p/b

print(int_to_the_power(2, -2))

armstrong = []
for i in range(10000):
    p = number_of_digits(i)
    a = []
    num = i
    for j in range(p):
        a.append(int(num % 10))
        num = int(num / 10)
    summa = 0
    for j in range(p):
        summa += int_to_the_power(a[j], p)
    if summa == i: armstrong.append(i)

print(armstrong)

# 4. Happy numbers
def happy_numbers(a, b):
    happies = []
    for i in range(a, b):        
        digits = i
        while number_of_digits(digits) != 1 or digits == 7:
            new_digits = 0
            for j in range(number_of_digits(digits)):
                new_digits += int_to_the_power((digits % 10), 2)
                digits //= 10
            digits = new_digits
        if int_to_the_power(digits, 2) == 1: happies.append(i)
    return happies

print(f"Happies: \n {happy_numbers(1, 100)}")
        
# 5. Very perfect numbers
def get_divisors(n):
    d = []
    div = n
    while div != 0:
        if n % div == 0: d.append(div)
        div -= 1
    return d

print(get_divisors(2))

def sum_of_divisors(divisors):
    sum = 0
    for num in divisors:
        sum += num
    return sum

def is_perfect(n):
    res = sum_of_divisors(get_divisors(sum_of_divisors(get_divisors(n))))
    if res == n * 2: return True
    else: return False

# Let's calculate the fifth very perfect number
perfects = []
i = 1
while len(perfects) < 5:
    if is_perfect(i): perfects.append(i)
    i += 1

print(perfects)
    
# How old is the captain?

import datetime
def get_digits(n):
    digits = []

    while n > 0:
        digits.append(n % 10)
        n = n // 10
    return digits

year = 2024
while (len(get_divisors(year)) != 8) or 7 not in get_digits(year):
    year -= 1
print(datetime.date.today().year - year, " years old the captain.")

# Chessboard
    




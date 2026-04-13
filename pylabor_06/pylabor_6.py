# Basics of functions
import math
def cubic(n):
    return n*n*n

def abs(n):
    if n >= 0: return n
    return (-1)*n


    
# Number of days in a month
day_amount_of_months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

# Leap year 
def is_leap_year(n):
    if n % 100 == 0 and n % 400 != 0: return False
    elif n % 4 == 0: return True
    else: return False 
    
# 4 Day of the year
def day_of_the_year_calculator(year_month_day):
    year, month, day = map(int, year_month_day.split(","))
    print(year, month, day)
    
    day_of_the_year = 0
    for d in range(month - 1):
        day_of_the_year += day_amount_of_months[d]
        
    day_of_the_year += day
    if is_leap_year(year) and month - 1 > 1:
        day_of_the_year += 1
    
    print(day_of_the_year)

# String which begins with an 'a'
def is_there_anyone_begins_with_an_a(line):
    text = line.split()
    for i in range(len(text)):
        if text[i][0] == 'a': return True
    return False

# 6 Switch the characters
def char_swithcer(word, pos, ch):
    if pos < 0 or pos >= len(word):
        raise ValueError("Invalid position: " + str(pos))
    return word[0:pos] + ch + word[pos+1:]

# 7 Smaller than the average

def average(szamok):
    return sum(szamok) / len(szamok)

def list_of_elements_below_average(szamok):
    szurt = []
    for x in szamok:
        if x < average(szamok):
            szurt.append(x)
    return szurt

            

def main():
    # 1
    #for i in range(-10, 10, 1):
    #   print(f"a: {i/10:5.2f}, a^3: {cubic(i/10):5.2f}, |a|: {abs(i/10):5.2f}, sin(a): {math.sin(i/10):5.2f}")    
    
    # 2
    #month = int(input("Give the number of the month "))
    #print(day_amount_of_months[month - 1])
    
    # 3
    print(is_leap_year(400))
    print(is_leap_year(200))
    print(is_leap_year(100))
    print(is_leap_year(300))

    # 4 
    #year_month_day = input("Give a date in the following format: 2000, 1, 1\n")
    #day_of_the_year_calculator(year_month_day)
    
    # 5
    # line = input("Give a sentence or a text: ")
    # print(is_there_anyone_begins_with_an_a(line))
    
    # 6 
    line = input("Give a word, a position and a character, so we can change a character in it: ")
    w, p, c = [x.strip() for x in line.split(",")]
    p = int(p)
    
    try:
        print(char_swithcer(w, p, c))
    except ValueError as e:
        print(e)        
        
    # 7
    szamok = [24, 31, 22, 43, 10, 84, 38, 44, 84, 56, 67, 51, 56, 84, 31, 65, 69, 83, 39]
    print(list_of_elements_below_average(szamok))
        
main()
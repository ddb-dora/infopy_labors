# Keresések, rendezések
# 1. Számkitaláló
import random
def number_guesser():
    n = random.randint(1, 1000)
    guess = int(input("Guess a number between 1 and 1000\n"))
    while(guess != n):
        if guess > n:
            guess = int(input("Smaller \n"))
        else: 
            guess = int(input("Bigger \n"))
    print("You guessed the correct number! \n")

# 2 
def number_guesser_backwards():
    top = 1000
    bottom = 1
    guess = 500         # It could be random generated
    print("Please enter according to the following: \n", 
          "t: the guess is correct \n",
          "b: guess a bigger number \n",
          "s: guess a smaller number \n")
    print(guess)
    answer = input()
    while(answer != 't'):
        if bottom > top:
            print("Something went wrong! Your answers are inconsistent.")
            return
        elif answer == 'b': 
            bottom = guess + 1
        elif answer == 's':
            top = guess - 1
        else: print("Wrong input! ")
        guess = (bottom + top) // 2
        print(guess)
        answer = (input())
    print("I figured it out.")
    
# 3 Bubble sort with an upgrade
def upgraded_bubble_sort(numbers):
    for j in range(len(numbers) - 1):
        for i in range(len(numbers) - 1 - j):
            if numbers[i] > numbers[i + 1]: 
                bubble = numbers[i]
                numbers[i] = numbers[i + 1]
                numbers[i + 1] = bubble
    return numbers
            
# 4 fibonacci
def fibonacci(n):
    nums = [0, 1]
    
    for i in range(2, n):
        if n > 1:
            nums.append(nums[i - 1] + nums[i - 2])
    return nums

# 5 5n^2 +- 4 rule, and I assume that we receive an integer
import math
def is_perfect_square(x):
    if x < 0: return False
    y = int(math.sqrt(x))
    return y * y == x
    
def is_fibonacci(n):
    if n == 0: return True
    a = 5 * n * n - 4
    b = 5 * n * n + 4
    print(is_perfect_square(a), is_perfect_square(b))
    return is_perfect_square(a) or is_perfect_square(b)
        

def main():
    # 1 
    # number_guesser()
    # 2
    # number_guesser_backwards()
    # 3
    # nums = [2, 9, 8, 1]
    # print(upgraded_bubble_sort(nums))
    # 4
    n = int(input("Give a number: \n"))
    fibo = fibonacci(n)
    print(f"The first {n} fibonacci number \n {fibo}")
    
    for i in range(5):
        f = int(input("Give a number to check if it is a fibonacci number: "))
        print(is_fibonacci(f))
main()
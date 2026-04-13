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
    
        
        


def main():
    # 1 
    # number_guesser()
    # 2
    number_guesser_backwards()
    
main()
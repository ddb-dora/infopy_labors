# In a column
name = input("What is your name? ")
for i in name:
    print(i)
# Without spaces
def without_spaces(text):
    text_spaceless = ''
    for i in text:
        if i != ' ':
            text_spaceless += i
    return text_spaceless

# Palindrom, for a single word
word = input("Enter a word: ")
palindrom = True
for i in range(len(word) - 1):
    if word[i] != word[(len(word) - 1 - i)]:
        palindrom = False

print(palindrom)

# Palindrom, for sentences
def is_palindrom(text):
    palindrom = True
    for i in range(len(text) - 1):
        if text[i] != text[len(text) - 1 - i]:
            palindrom = False
    return palindrom

text = input("Give a sentence: ")
print(is_palindrom(without_spaces((text.lower()))))

# Trimming
text = input("Give some text: ")
def trimmer(text):
    begin = 0
    while begin < len(text) and text[begin] == ' ':
        begin += 1
    
    end = len(text) - 1
    while end >= 0 and text[end] == ' ':
        end -= 1
    trimmed  = text[begin:end+1]
    print('"' + trimmed + '"')

trimmer(text)

# Name exchange
original = input("What is your name? ")
name = original.split(' ')
changed = name[1]
changed += ' '
changed += name[0]
print(changed)

# SpOngEbob MOcKiNG MeMe
import random
text = "spongebob mocking meme"
meme = ''
for i in text:
    big_or_small = random.randint(0, 1)
    if big_or_small == 0:
        meme += i.lower()
    else:
        meme += i.upper()

print(meme)

# Read in words until empty line
print("Type words and hit enter when you finished with the list!\n")
shopping_list = []
line = input()
while line != "":
    shopping_list.append(line)
    line = input()
print(shopping_list)

# List of 10 elements
pita = list("Pitagorasz")

for i in range(10):
    for j in range(len(pita)):
        print(pita[j], end=' ')
    print()
    temp = pita.pop(0)
    pita.append(temp)
# Ceasar code
text = input("Give some text for encoding! ")
text.lower()
text_encripted = ''
for i in text:
    if i == 'z':
        text_encripted += 'a'
    else:
        text_encripted += (chr(ord(i) + 1))

print(text_encripted)

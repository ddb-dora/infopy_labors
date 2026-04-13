
def birdlanguage(text):
    bird_text = ''
    for c in text:
        if c == 'a' or c == 'e' or c == 'i' or c == 'o' or c == 'u':
            bird_text = bird_text + c + 'v' + c
        else:
            bird_text = bird_text + c
    return bird_text
        
def is_vowel(c):
    if c == 'a' or c == 'e' or c == 'i' or c == 'o' or c == 'u': return True
    else: return False
    


def main():
    text = input("Give some words: ")
    print(birdlanguage(text))

main()
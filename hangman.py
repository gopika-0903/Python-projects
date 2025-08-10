import random
words=["unicorn", "balloon", "cupcake", "puzzle", "karaoke","marvel", "disney", "pirates", "popcorn", "circus","zombie", "superman", "arcade","bubbles", "slumber","rollercoaster", "treasure", "snowman", "fireworks", "magic"]
hangman={0:("   ",
            "   ",
            "   "),

         1:(" o ",
            "   ",
            "   "),

         2:(" o ",
            " | ",
            "   "),

         3:(" o ",
            "/| ",
            "   "),

         4:(" o ",
            "/|\\",
            "   "),

         5:(" o ",
            "/|\\",
            "/  "),

         6:(" o ",
            "/|\\",
            "/ \\"),
         }

def showman(wrong_guesses):
    print("______________________")
    for line in hangman[wrong_guesses]:
        print(line,end=" ")
        print()
    print("______________________")

def showhint(hint):
    print("Your guesses: ",end=" ")
    print(*hint)

def showans(answer):
    print(f"The correct answer is {answer.upper()}")


def main():
    is_palying=True
    wrong_guesses=0
    guessed_letters=set()
    answer=random.choice(words)
    hint=["_"]*len(answer)
    while(is_palying):
        showman(wrong_guesses)
        showhint(hint)
        guess=input("Enter your guess: ").lower()

        if  len(guess)!=1 or not guess.isalpha():
            print("Invalid... Please enter a letter")
            continue   
        if guess in guessed_letters:
            print(f"The letter \'{guess}\' is already guessed....")
        elif guess in answer:
            for i in range(len(answer)):
                if answer[i]==guess:
                    hint[i]=guess
            guessed_letters.add(guess)
        
        if guess not in answer:
            guessed_letters.add(guess)
            wrong_guesses+=1
        
        if wrong_guesses>=len(answer):
            showman(wrong_guesses)
            showhint(hint)
            showans(answer)
            print("YOU LOSE !!!!!")
            is_palying=False
        
        if '_' not in hint:
            showman()
            showans()
            print("YOU WON!!!!!!")
            is_palying=False
    print("THANKS FOR PLAYING")
            
    

if __name__=='__main__':
    main()
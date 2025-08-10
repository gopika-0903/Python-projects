import random

low=1
high=100
ans=random.randint(low,high)
guesses=0
print("----------GUESS NUMBER GAME-----------")
while True:
    guess=(input(f"enter a number between {low} and {high}:"))
    if guess.isdigit():
        guess=int(guess)
        guesses+=1
        if guess>high or guess<low:
            print("THAT'S NOT WITHIN RANGE!!!!!!!!!")
        else:
            if guess<ans:
                print(f"{guess} is too low!!")
            elif guess>ans:
                print(f"{guess} is too high!!")
            else:
                print("THAT'S THE RIGHT ANSWER !!!")
                print(f"No of guesses:{guesses}")
                break
    else:
        print("INVALID--->ENTER ONLY NUMBERS!!!!!!!!!!")
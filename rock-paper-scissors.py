import random

choices=('rock','paper','scissors')
score=0
is_playing=True
while is_playing:
    computer=random.choice(choices)
    player=None
    while player not in choices:
        player=input("enter a choice ('rock','paper','scissors'): ").lower()

    print(f"Your Move:{player}")
    print(f"Computer Move:{computer}")

    if computer==player:
        print("It's a Tie!!!")
    elif (computer=='paper' and player=='scissors') or (computer=='rock' and player=='paper') or (computer=='scissors' and player=='rock'):
        print("You Won !!!!!")
        score+=1
    else:
        print("You Lose !!")
    
    print()
    if not (input("Wanna Play again???(Y?N)").lower()=='y'):
        is_playing=False

print(f"YOUR SCORE: {score}")
print("---------------Thanks for playing-----------------")

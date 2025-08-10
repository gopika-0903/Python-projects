#print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
#● ┌ ─ ┐ │ └ ┘

import random

dice={
    1:("┌─────────┐",
       "│         │",
       "│    ●    │",
       "│         │",
       "└─────────┘"),
    2:("┌─────────┐",
       "│ ●       │",
       "│         │",
       "│       ● │",
       "└─────────┘"),
    3:("┌─────────┐",
       "│ ●       │",
       "│    ●    │",
       "│       ● │",
       "└─────────┘"),
    4:("┌─────────┐",
       "│ ●     ● │",
       "│         │",
       "│ ●     ● │",
       "└─────────┘"),  
    5:("┌─────────┐",
       "│ ●     ● │",
       "│    ●    │",
       "│ ●     ● │",
       "└─────────┘"),
    6:("┌─────────┐",
       "│ ●  ●  ● │",
       "│         │",
       "│ ●  ●  ● │",
       "└─────────┘")
    }

n=int(input("enter the number of dice:"))
total=0
dices=[]
for i in range(n):
    r=random.randint(1,6)
    dices.append(r)
    total+=r
for i in range(5):
    for d in dices:
        print(dice[d][i],end=" ")
    print()
print(f"The value of dices are : { dices} and total is {total}")
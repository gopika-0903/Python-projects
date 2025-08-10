questions=(("1.What is the capital of India?"),
           ("2.How many days are there in a week?"),
           ("3.Which planet is known as the Red Planet?"),
           ("4.What is the national animal of India?"),
           ("5.Which color is formed by mixing red and yellow?"))
options=((" a) Mumbai\n b) Chennai\n c) New Delhi \n d) Kolkata"),
         (" a) 5\n b) 6\n c) 7\n d) 8"),
         (" a) Earth\n b) Mars\n c) Jupiter\n d) Venus"),
         (" a) Lion\n b) Elephant\n c) Tiger\n d) Leopard"),
         (" a) Green\n b) Blue\n c) Orange\n d) Purple"))
answers=("c","c","b","c","c")
guesses=[]
q_no=0
score=0
print("---------QUIZ--------")

for q in questions:
    print(q)
    print("OPTIONS:")
    print(options[q_no])
    print()
    guess=input("enter your guess:")
    guesses.append(guess)
    if guess==answers[q_no]:
        print("CORRECT ANSWER!!!!")
        score+=1
    else:
        print("OOPS!...INCORRECT ANSWER")
    q_no+=1
    print()

score=int((score//len(questions))*100)
print("----------------------RESULTS------------------")
print("your guesses: ",end=" ")
print(*guesses)
print("correct answers: ",end=" ")
print(*answers)
print()
print(f"YOUR SCORE IS : {score}%")
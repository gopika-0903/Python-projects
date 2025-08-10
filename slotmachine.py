import random

def spinrow(symbols):
    result=[random.choice(symbols) for _ in range(3)]
    return result
def printrow(row):
    print(" | ".join(row))
def payout(row,bet):
    if row[0]==row[1]==row[2]:
        match row[0]:
            case '🍉':
                return bet*2
            case '🍋':
                return bet*4
            case '🍒':
                return bet*5
            case '🍓':
                return bet*10
            case '🌟':
                return bet*20

    else:
        return 0
    
def main():
    print("----------------------------------------")
    print("---------SYMBOLS: 🍉🍋🍒🍓🌟---------")
    print("----------------------------------------")
    symbols=['🍉','🍋','🍒','🍓','🌟']
    is_playing=True
    balance=100
    while is_playing:
        print(f"YOUR CURRENT BALANCE IS ${balance}")

        if balance<=0:
            print("Insufficient balance.... You Lost")
            break

        bet=input("Enter the bet amount: ")
        if not bet.isdigit():
            print("Please enter a valid bet amount")
            continue

        bet=int(bet)
        if bet<=0:
            print("Bet value must be greater than zero")
            continue

        row=spinrow(symbols)
        printrow(row)
        
        payoutamount=payout(row,bet)

        if payoutamount>0:
            balance+=payoutamount
            print(f"You Won ${payoutamount} ")
        else:
            print("YOU LOST!!! TRY AGAIN")
        
        if (input("Do you want to spin again (y/n): ").upper())!='Y':
            is_playing=False

    print("---------Game Over !!--------")
    print("-----------------------------")
    print(f"your balance is {balance}")
    print("-----------------------------")
















if __name__=='__main__':
    main()
items=[]
prices=[]
total=0
while True:
    item=input("enter the name of item or 'q' to Quit :")
    if item.lower()=='q':
        break
    else:
        items.append(item)
        p=int(input(f"enter the price of the {item} in $: "))
        prices.append(p)
        total+=p
print("----------YOUR CART ITEMS-----------")
print(*items)
print(f"\n Your total : {total}")

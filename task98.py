#Digital Wallet: Create a menu-driven wallet with add money, spend money and check balance.
balance=0
while True:
    m=int(input("Enter a numner [1 to 4] :"))
    if m==1:
        add=int(input("Enter amount:"))
        balance +=add
        print("Add money:",balance)
    elif m==2:
        spent=int(input("Enter amount:"))
        if spent<=balance:
            balance -=spent
            print("Spent money:",balance)
        else:
            print("Insufficient amount")
    elif m==3:
        print("Check balance:",balance)
    elif m==4:
        print("Exit...")
        break
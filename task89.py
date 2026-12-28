#ATM Simulation: Implement balance check, deposit, withdrawal and exit operations.
balance=int(input("Enter balance amount:"))
m=int(input("Enter a number [1 to 3] :"))
if balance>1000:
    if m<0:
        print("Invalid Number")
    elif m==1:
        deposit=int(input("Enter amount:"))
        balance +=deposit
        print("Money Deposit...",balance)
    elif m==2:
        with_draw=int(input("Enter amount:"))
        balance -=with_draw
        print("Money Withdrawal...",balance)
    elif m==3:
        print("Exit...")
else:
    print("Balance less than 1000 rupees")
#Online Food Ordering: Display a menu, accept multiple items and generate the final bill.
menu={"briyani":300,"fried_rice":200,"mandi":1500,"noodles":350}
s=0
for i in range(2):
    a=input("Enter item:")
    b=int(input('item Quantity:'))
    if a in menu:
        s +=menu[a]*b
    else:
        print("Item not available")
print("Final bill:",s)
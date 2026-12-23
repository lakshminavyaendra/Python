order=int(input("Enter order price amount:"))
if order>=2000 and order<=3000:
    a=order*2/100
    gtotal=order-a
    print("the total price after discount:",gtotal)
elif order>=3100 and order<=6000:
    a=order*4/100
    gtotal=order-a
    print("The total price after discount:",gtotal)
elif order>=6100 and order<=8000:
    a=order*6/100
    gtotal=order-a
    print("The total price after discount:",gtotal)
elif order>=8100 and order<=10000:
    a=order*12/100
    gtotal=order-a
    print("The total price after discount:",gtotal)
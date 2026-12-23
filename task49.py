print("TICKET PRICING SYSTEM")
age=int(input("Enter your age:"))
if age<8:
    print("Free Entry")
elif age>=8 and age<=17:
    a=120
    print("the price of a ticket is:",a,'/-')
elif age>= 18:
    a=500
    print("The price of a ticket is:",a,'/-')
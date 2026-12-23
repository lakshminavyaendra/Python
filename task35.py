m=int(input("Enter m value:"))
n=int(input("Enter n value:"))
symbol=input("Enter a symbol[+,-,*,/,%,//,**] :")
if m==0 and m==0:
    print("Enter valid number")
elif symbol=='+':
    print("Addition:",m+n)
elif symbol=='-':
    print("Subtraction:",m-n)
elif symbol=='*':
    print("Multiplication:",m*n)
elif symbol=='/':
    print("Divison:",m/n)
elif symbol=='//':
    print("floor Divison:",m//n)
elif symbol=='%':
    print("Modules:",m%n)
elif symbol=='**':
    print("Exponent:",m**n)
a=int(input("Enter a number:"))
b=int(input("Enter b number:"))
if a>b:
    print(a," is greater than",b)
elif b>a:
    print(b,"is greater than",a)
elif a==b:
    print(a,"is equal to",b)
elif a!=b:
    print(a,"is not equal to",b)
else:
    print("Invalid numbers")
n=2
for i in range(n+1):
    a=int(input("Enter a value:"))
    b=int(input("Enter b value:"))
    print("Before swapping:",'\tA',a,'\tB',b)
    a,b=b,a
    print("After swapping:",'\tA',a,'\tB',b)
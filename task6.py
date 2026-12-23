n=2
for i in range(n+1):
    a=int(input("Enter a value:"))
    b=int(input("Enter b value:"))
    print("Before Swapping:",'\tA',a,'\tB',b)
    temp=a
    a=b
    b=temp
    print("After swapping:",'\tA',a,'\tB',b)
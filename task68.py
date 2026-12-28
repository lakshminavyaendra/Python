n=int(input("Enter a number:"))
s=0
if n<0:
    n=abs(n)
for i in range(1,n):
    if n%i==0:
        s=s+i
if s==n:
    print("Perfect number of",n,"is :",s)
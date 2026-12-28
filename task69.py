n=int(input("Enter a number:"))
k=n
s=0
while n>0:
    rem=n%10
    fact=1
    while rem>0:
        fact=fact *rem
        rem=rem-1
    n=n//10
    s=s+fact
if s==k:
    print(s,"It is Strong number")
else:
    print("It is not Strong number")

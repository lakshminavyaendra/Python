n=int(input("Enter a number:"))
k=n
s=0
while n>0:
    rem=n%10
    s=s+(rem**3)
    n=n//10
if s==k:
    print(k,"Is a Armstrong number")
else:
    print(k,"Is not a Armstrong number") 
n=int(input("Enter a number:"))
count=0
for i in range(1,n+1):
    if n%i==0:
        print(i,end=' ')
        count=count+1
if count==2:
    print("It is a prime")
else:
    print("It is not a prime")
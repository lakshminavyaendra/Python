#Find the frequency of each digit in a number
n=int(input("Enter a number:"))
k=n

while n>0:
    rem=n%10
    count=0
    temp=k

    while temp>0:
        r=temp%10
        if rem==r:
            count=count+1
        temp=temp//10

    print(rem,"occurs",count,"times")
    n=n//10
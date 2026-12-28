for i in range(1,1001):
    n=i
    k=n
    s=0
    while n>0:
        rem=n%10
        s=s+(rem**3)
        n=n//10
    if s==k:
        print(k) 


 
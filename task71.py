for i in range(1,1001):
    n=i
    k=i
    s=0
    while n>0:
        rem=n%10
        s=(s*10)+rem
        n=n//10
    if s==k:
        print(s,end=' ')
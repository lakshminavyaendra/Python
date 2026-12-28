n=int(input("Enter a number:"))
m=int(input("Enter a number:"))
gcd=0
for i in range(1,n+1):
    if n%i==0 and m%i==0:
        gcd=i
print("GCD",gcd)
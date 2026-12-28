#Find the product of digits of a number.
n=int(input("Enter a number:"))
s=1
while n>0:
    rem=n%10
    s=s*rem
    n=n//10
print("Product of a number:",s)
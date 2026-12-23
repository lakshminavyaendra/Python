n=int(input("Enter a number:"))
k=n
s=0
while n>0:
    rem=n%10
    s=(s*10)+rem
    n=n//10
print(s)
if s==k:
     print(k,"Is a Palindrome")
else:
     print(k,"Is not a Plaindrome")
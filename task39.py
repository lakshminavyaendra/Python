a=int(input("Enter a value:"))
b=int(input("Enter b value:"))
c=int(input("Enter c value:"))
if a<b and a<c:
    print("a is smaller")
elif b<a and b<c:
    print("b is smaller")
elif c<a and c<b:
    print("c is smaller")
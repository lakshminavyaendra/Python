a=input("Enter a character:")
if a.isupper():
    print("A is in Uppercase")
elif a.islower():
    print("A is in Lowercase")
elif a.isdigit():
    print("A is a Digit")
else:
    print("It is Special character")
#Create a password validation program with minimum length, uppercase, lowercase, digit 
# and special-character conditions.
pswd=input("Enter password:")
if len(pswd)<=12:
    print("Password created successfully")
else:
    print("Invalid password")
n=2
for i in range(n+1):
    P=int(input("Enter principal amount:"))
    R=float(input("Enter rate of interest:"))
    T=int(input("Enter time:"))
    SI=(P*R*T)/100
    print("Simple Interest:",SI)
income=int(input("Enter your income for year:"))
if income >0 and income<=300000:
    print("No Tax")
elif income>300000 and income<=600000:
    a=(income-300000)*5/100
    #b=a+income
    print(a,"5% Income Tax")
elif income>600000 and income<=900000:
    a=15000+(income-600000)*10/100
    #b=a+income
    print(a,"10% Income Tax")

#Electricity Bill Generator: Generate bills based on consumption slabs.
unit=int(input("Enter one unit is:"))
units=int(input("Enter no. of units:"))
total=unit*units
if total>500 and total<=1000:
    print("Less Power Consumption...",total)
elif total>1000 and total<=2500:
    print('Normal power consumption',total)
elif total>3000:
    print("More Power consumption",total)
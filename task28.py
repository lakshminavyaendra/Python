unit=int(input("Enter no. of units:"))
rate=int(input("Enter gst:"))
unit_1=20
total=unit*unit_1
gst1=total*rate/100
gtotal=total+gst1
print("No.of units consumed",unit)
print("Total amount:",total)
print("Total amount with gst:",gtotal)

#Electricity Usage Analyzer: Accept daily electricity consumption for 7 days and calculate total, average 
# and maximum usage.
s=0
unit=4
for i in range(7):
    units=int(input("Enter units per day:"))
    s +=unit*units
avg=s/7
print("Total:",s)
print("Average:",avg)
if avg<=1000:
    print("Normal Usage")
else:
    print("Maximum usage")

    
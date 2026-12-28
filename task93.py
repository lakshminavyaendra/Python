#Employee Attendance System: Calculate present days, absent days and attendance percentage.
wd=int(input("Enter no. of working days:"))
p=int(input("Enter no. of days present:"))
attendence_percent=p/wd*100
a=wd-p
print("Present Days:",p)
print("Absent Days:",a)
print("Attendence Percentage:",int(attendence_percent),"%")
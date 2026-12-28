#Employee Salary Calculator: Calculate gross salary, deductions and net salary.
total=0
gtotal=0
basic=int(input("Enter your salary:"))
hra=int(input('Enter hra:'))
da=int(input("Enter da"))
tax=int(input("Enter tax:"))
deduction=int(input("Enter other deduction:"))
total=basic+hra+da
gtotal=tax+deduction
net_salary=total-gtotal
print("Basic Salary:",total)
print("Deduction:",gtotal)
print("Net salary:",net_salary)

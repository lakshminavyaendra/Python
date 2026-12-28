#Bank Interest Calculator: Calculate simple and compound interest.
principal_amount=int(input("Enter amount:"))
interest=int(input("Enterr rate of interest:"))
time=int(input("Enter duration:"))
simple=principal_amount*interest*time/100
simple_total=principal_amount+simple
ci_total=principal_amount*((1 + interest / 100) ** time)
ci=ci_total-principal_amount
print("Simple Interest:",simple)
print("Compund Interest:",ci)
#COMPUND INTEREST

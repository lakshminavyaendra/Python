weight=int(input("Enter user weight:"))
height=float(input("Enter user height"))
bmi=weight/(height*height)
if bmi<18.5:
    print(bmi,"Underweight")
elif bmi>18.5 and bmi<=24.9:
    print(bmi,"Normal weight")
elif bmi>=25.0 and bmi<=29.9:
    print(bmi,"Overweight")
elif bmi>=30.0:
    print(bmi,"Obese")
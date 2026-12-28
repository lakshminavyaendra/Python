#Student Marks Management: Take 5 subject marks and calculate total, average, grade and result.
s=0
for i in range(1,6):
    marks=int(input("Enter Subject marks:"))
    s=s+marks
avg=marks/5
print('Total:',s)
print('Average:',avg)
if s>=140 and s<=150:
    print("A Grade")
elif s>=130 and s<140:
    print("B Grade")
elif s>=120 and s<130:
    print("C Grade")
elif s>=110 and s<120:
    print("D Grade")
else:
    print("Failed")
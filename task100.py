# Employee Performance Evaluation: Accept employee name, attendance percentage, task completion percentage and 
# performance score, then generate a performance report.
list1=["Employee name:",
       "Attendance Percentage:",
       "Task Completion percentage:",
       "Performance score:"]
answers=["navya","86%","72%","94%"]
for i in range(len(list1)):
    a=input(list1[i])
    if a==answers[i]:
        print(a)
    else:
        print("wrong answers")
print("Employee name:",answers[0])
print("Attendance Percentage:",answers[1])
print("Task Completion percentage:",answers[2])
print("Performance score:",answers[3])
#Quiz Application: Ask 10 questions, validate answers and calculate the final score.
count=0
list1=["What is the smallest prime number?",
       "What is the hcf of 12 and 18?",
       "what is the lcm of 4 and 6?",
       "40 percent of 200 is",
       "what is the square root of 144?",
       "121%11 the result?"]
answers=[2,6,12,80,12,0]
for i in range(len(list1)):
    a=int(input(list1[i]))
    if a==answers[i]:
        count=count+1
    else:
        print("wrong answers")
print("The final score is:",count)


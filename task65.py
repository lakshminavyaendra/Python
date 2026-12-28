List=[]
for i in range(3):
    a=int(input("Enter a number:"))
    List.append(a)
    List.sort()
print("Sorted:",List)
print("Second largest element:",List[1])
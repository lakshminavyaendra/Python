# Print a repeated-digit triangle: 1 / 22 / 333 / 4444 / 55555.
for i in range(5):
    k=1
    for j in range(i+1):
         k=k+1
         print(k,end=' ')
    print()
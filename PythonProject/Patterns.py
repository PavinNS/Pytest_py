"""for i in range(1,5):
    print("*"*i)

for i in range(1,5):
    for j in range(1,i+1):
        print(1,end=" ")
    print()
"""
for i in range(1,6):
    for j in range(i,i-1):
        print(i,end=" ")
    print()
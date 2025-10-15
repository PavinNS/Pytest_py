'''
try:
    code to execute
catch:
    code to execute
'''
emp = 10
#print(emp/0) #ZeroDivisionError: division by zero
try:
    emp1=emp/0
    print(emp1)
except:
    print("Enter Denominator greater than zero")    #It wont throw any exception
finally:
    print("Finished")

try:
    emp1=emp/0
    print(emp1)
    lst=[1,2,3,4,5]
    print(lst[10])
except IndexError:
    print("Index out of range")
except ZeroDivisionError:
    print("Enter Denominator greater than zero")
finally:
    print("Finished")

'''
Types of exceptions:
1. Type Error --> print("a"+5)
2. Name Error --> print(unknown)  ->undeclared
'''
#ELSE in Exception Handling
try:
    lst=[1,2,3,4,5]
    print(lst[1])
except IndexError:
    print("Index out of range")
else:
    print("No exception found")
finally:
    print("Finished")
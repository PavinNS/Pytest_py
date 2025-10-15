set1 = {1, 2, 3,4,5,6,7,8,9}
print(set1)

#remove --> Deletes the arguments and does not accept without argument
#set1.remove(3)
#set1.remove(9)
#print(set1)

#Discard  Deletes the arguments and does not accept without argument
#set1.discard(9)
#print(set1)

#Difference between remove and Discard
    #If the element given is not present in set remove will throw an error but
    #Discard will not throw the error even the element is not present in set.

#Pop  --> Removes the random number and it doesn't take arguments
#set1.pop()
#print(set1)

#Clear --> Set will be empty and set does not get deleted
#set1.clear()
#print(set1)

#Delete --> Deletes the Entire Set
#del set1
#print(set1)

#Printing Even numbers in Set
evenset={1,2,8,47,9,6}
for x in evenset:
    if x%2==0:
        print(x)

#Methods in Set

set2 = {1,2,3,4,5}
set3={10,20,30,40,50,60}

#Union -->Joins two sets
set4=set2.union(set3)
print(set4)

#Line Seperator
set5=set2|set3
print(set5)

#Add one or more set
set6={30,54,28,85}

set7=set6.union(set1,set2,set3,set4,set5)
print(set7)

set8=set6|set5|set7
print(set8)


#using tuples
tup1=(20,75,378,75,38,29,65)
set9=set8.union(tup1)
print(set9)

#update  --> it will update the existing set

num1={36,46,76,38,29}
num2={20,84,29,90,37}
num1.update(num2)
print(num1)

#Intersection  -->Prints the common values and eliminates the other numbers
inter1={94,74,29,48}
inter2={92,48,44,79}
print(inter1.intersection(inter2))
print(inter2.intersection(inter1))
print(inter2.intersection(inter2))

#For intersection we use ampersend symbol (&)
inter3=inter1 & inter2
print(inter3)

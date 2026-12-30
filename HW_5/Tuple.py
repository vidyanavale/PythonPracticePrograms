
"""
#tuple: 
# 1. it is collection of homogenious and heterogenious data elements.
#2. It is sequence Data type
#3. It is Ordered collection
#4. It is Immutable means once created can not be modify
#5. It can have duplicate values.

"""

tuple1 =(1,3,4,6,5,8)
print(tuple1,type(tuple1))

t1=tuple((20,54,78,54,67))
print(t1,type(t1))

#tuple with one elements
#t2=tuple(5,)
#print(t2,type(t2))

#empty tuple

t3=()
print(t3,type(t3))

#immutable
#t1[2]=30

#iterate in tuple
for i in tuple1:
    print(i)

#nested tuple

nested =(1,2,(3,4),5,6)
print(nested) # (1,2,(3,4),5)
print(nested[1])  #2
print(nested[2][0]) #3
print(nested[2][1]) #4

#slicing
#all elements
num=(1,2,3,4,5,6,7,8,9)
print(num[:])  #1, 2, 3 4 5 6 7 8 9 
print(num[::]) #1 2 3 4 5 6 7 8 9 

#reverse
print(num[::-1])   #9 8 7 6 4 3 2 1

#print elements starting from index 2
print(num[2:])   #3 4 5 6 7 8 9 

#print elements starting from index 0 to 3
print(num[0:3]) #1,2,3,4 

#get every third element starting from 2 to 8 exclusive
print(num[2:8:3])  #(3, 6)

#get element from index 1 to 4 (exclude 4) 
print(num[1:4])  #2,3,4

#get elements from index -2 up to end
print(num[-2:])  #(8, 9)

#from index 0 to index -3 excludeing -3
print(num[0:-3])  #(1, 2, 3, 4, 5, 6)

#from -4 to -1 exclude -1
print(num[-4:-1])  # (6, 7, 8)

#get every second element from -8 to -1
print(num[-8:-1:2])  #(2, 4, 6, 8)

#concatenation of tuple
t1=(1,2,34,5,6,6)
t2=(13,24,34,56,67,6)
concatenation=t1+t2
print(concatenation) # (1, 2, 34, 5, 6, 6, 13, 24, 34, 56, 67, 6)

#repetation of elements or tupels
result = t1*3
print(result)  #(1, 2, 34, 5, 6, 6, 1, 2, 34, 5, 6, 6, 1, 2, 34, 5, 6, 6)

#count(elements):returns first occurence posotion of an elements
t3=(1,2,34,5,6,6)
print("6 appears:",t3.count(6))

#index(elements): returns first occurance position or index of an element
print("2 apperace first at index :",t3.index(2))  #2 apperace first at index : 1
print("5 apperace first at index :",t3.index(5)) #5 apperace first at index : 3

#len()
print("number of elements in t3:",len(t3))  #number of elements in t3: 6

#max,min
print("Max from tuple is:",max(t3))

print("Min from tuple is:",min(t3)) 

#tuple packing :Assigning multiple comma seperated value without() 
# to atuple variable is called tuple packing;

student="Akash",90,34
print(student,type(student))  #('Akash', 90, 34) <class 'tuple'>

#tuple unpacking : breaks the tuple into multiple variables

emp=(101,"SARA",43)
eid,ename,sal =emp;
print(eid)    #101
print(ename)   #SARA
print(sal)  #43

#conversion of list into tuple

#list=[23,45,65,78,76]
#t1=tuple1(list)
#print(t1,type(t1))

#find to check if an element present in tuple
t5=(32,4,5,6,7)
t4=int(input("enter the value:"))

flag=0
for i in t5:
    if i== t4:
     flag=1
     break
if flag==1: 
  print("present",i)
else:
  print("not present")







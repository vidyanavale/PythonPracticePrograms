"""
dictionary:
#1.It is a map data structure
#2. store data in key value pair
#3. it is ordered collection
#4. it is mutable
#5. key must be unique.
#6 values can contain duplicates
#7 key can not be midified
# key and value can have different data type;
"""

#declaration: {}
emp={101:"Vidya",102:"RAnju",103:"Vinod",104:"Rutuja",101:"Shiv"}
print(emp,type(emp))

#dict()
stud =dict({12:"Asshu",24:"Aru",13:"Ram",10:"Amol",11:"Shivashree"})
print(stud,type(stud))

#empty dict
empty ={}
empty1=dict()
print(empty1,type(empty1))

#print dictionary
print("emp =",emp)

#iterate :here it will print only keys
for key in emp:
    print(key)

#print values 
for value in emp.values():
    print(value)

#print entries:
for key,value in emp.items():
    print(key,"-",value)

#Acces using keys
print("Emp -101:",emp[101])

#Add new Elements
emp[105] ="Advika"
print(emp)

#update
emp[104]="Vallabh"
print(emp)

#removing items from a dictionary 

#pop(key): remove and returns the value

name=emp.pop(102)
print("print after removing 102:",emp)

#popitems():removes last key value pair

print("REmoved:",emp.popitem(),"After removing",emp)

#del : it deletes the key value pair
del emp[104]
print(emp)

#clear : it will deletes all entries;
emp.clear()
print(emp)

#nested Dictionary

stud ={
"Vidya":{"age":35,"grade":"A"},
"Amol":{"Age:":37,"grade":"B"}
}
print("Grade of Rudrasnsh:",stud["Vidya"]["grade"])
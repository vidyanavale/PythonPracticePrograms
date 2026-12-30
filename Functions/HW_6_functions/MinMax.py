#Write a function find_max_min() that accepts a list of numbers and returns the maximum and minimum elements.
#  Display both values.



def find_max_min(list1):

    result1=max(list1)
    result2=min(list1)
    return result1,result2

list1=[1,2,3,4,5,6,7]
msg1,msg2=find_max_min(list1)
print("Max from the list is",msg1)

print("Min from the list is",msg2)


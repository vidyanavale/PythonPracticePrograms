#Write a function calculate_sum_avg() that accepts a list of numbers and returns the sum and average of the elements.
#  Display both results.

list_of_numbers=[]
n= int(input("enter the number of elements:"))

for i in range(n):
    num=int(input("enter the numer"))
    list_of_numbers.append(num)
print(list_of_numbers);

def find_sum(list_of_numbers):
    sum=0
    for i in list_of_numbers :
        sum+=i
    return sum

result=find_sum(list_of_numbers)
print("sum of list of numbers is:",result)

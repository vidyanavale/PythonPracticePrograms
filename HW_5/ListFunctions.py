#write a python program to find the sum of all items in a list;
list1 =[1,2,4,5,7,45,67]

sum=0
for i in list1:
    sum +=i

print("Sum of all items in alist is:",sum)

#Python program to remove duplicates from a list
numbers = [10, 20, 10, 30, 20, 40, 50]

uniqueList = []

for num in numbers:
    if num not in uniqueList:
        uniqueList.append(num)

print("Original list:", numbers)
print("List after removing duplicates:", uniqueList)


#Python program to check whether a given string is present in a list

fruits = ["apple", "banana", "mango", "orange"]

word = input("Enter a fruit name: ")

if word in fruits:
    print("String is present in the list")
else:
    print("String is not present in the list")


fruits = ["apple", "banana", "mango", "orange"]

word = input("Enter a fruit name: ")

found = False

for fruit in fruits:
    if fruit == word:
        found = True
        break

if found:
    print("String is present")
else:
    print("String is not present")


numbers = [10, 20, 10, 30, 10, 40, 20]

num = int(input("Enter the number to search: "))

count = 0

for n in numbers:
    if n == num:
        count += 1

print("Number of occurrences:", count)

numbers = [10, 20, 10, 30, 10, 40, 20]

num = int(input("Enter number: "))

print("Occurrences:", numbers.count(num))
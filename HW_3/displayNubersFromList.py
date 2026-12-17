#display numbers from a list
list=[12,23,14,34,56,78,86]

for i in list:
    print(i,end="\t")

# count total number of digits in a number

num=int(input("enter the number:"))
count =0
while num>0:
    num= num // 10
    count+=1
print(count)
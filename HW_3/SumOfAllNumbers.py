#calculate the sum of all the numbers with in the given range
# susing while loop
i=1
sum=0
while i<=50:
    sum=sum+i
    i+=1
print(sum)

#using for loop with range

start =int(input("enter the starting number:"))
end=int(input("enter the ending number:"))

sum=0
for i in range(start,end+1):
    sum=sum+i
print(sum)

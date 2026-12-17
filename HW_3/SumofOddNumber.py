

i=1
sum=0
while i<=50:
    sum=sum+i
    i+=2
print(sum)

start =int(input("enter the starting number:"))
end=int(input("enter the ending number:"))

sum=0
for i in range(start,end+1):
    if i % 2 !=0:
        sum=sum+i
print(sum)
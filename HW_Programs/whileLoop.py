#print 1 to 10 numbers using while loop


"""
i=1
while(i<=10):
 print(i)
 i+=1
"""
 #print sum of first 10 natural numbers

"""
i=1;
sum=0
while i<=10:
    sum+=1
    i+=1

print(sum)

"""
#revere of number 

num=int(input("enter the number"))
rev=0
while num>0:
    rem=num%10
    num=num//10
    rev=(rev*10)+rem
print(rev)
# without rem Reverse the digits with for loop

num=input("Enter the number:")
rev= ""
for digit in num:
    rev= digit+rev
print("reverse of number without REM is:",rev)

linums=[10,20,30,40,50,60,70,10]

for val in linums:
    if val==50:
        break
    print(val,end="\t")
print("\n")
print(" I am Outside")

linums=[10,20,30,40,50,60,70,10]

for val in linums:
    if val==50:
        continue
    print(val,end="\t")
print("\n")
print(" I am Outside")

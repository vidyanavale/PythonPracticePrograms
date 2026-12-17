#print 1 to 10 numbers using range function.
print("Print 1 to 10 numbers:")
for i in range(1,11,1):
    print(i)

#print 10 to 1 numbers using range function.
print("Print 10 to 1 numbers:")
for i in range(10,0,-1):
    print(i)

#print Odd numbers between 1-50 using range function.
print("Print ODD numbers from 1-50 numbers:")
for i in range(1,51,2):
    print(i)

# Accept the number from user and calculate it multiplication table using range()

num=int(input("Enter the number:"))
for i in range(1,11):
   res=(i*num)
   print(res)
# Accept the number from user and calculate it factorial using range()

num=int(input("Enter the number:"))
fact=1
for i in range(1,num+1):
    fact =fact * i
print(f"Factorial of number is:",{fact})
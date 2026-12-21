#Accept 3 numbers from user and find the second largest number

a=int(input("enter the number 1:"))
b=int(input("enter the number 2:"))
c=int(input("enter the number 3:"))

if(a >= b and a <= c ) or (a <= b and a >= c):
    print(f"{a}-Second Largest Number")
elif(b >= a and b <= c) or (b <= a and b >=c ):
    print(f"{b}-Second Largest Number")
else:
    print(f"{c}-Second Largest Number")
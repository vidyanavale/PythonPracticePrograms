#write a program to accept two digit number from the user and check whether it is even or odd

num=int(input("Enter the Two digit number:"))

if num>=10 and num<=99:
    if(num%2==0):
        print("Number is even")
    else:
        print("number is ODD")
else:
    print("Please enter the valid two digit number")

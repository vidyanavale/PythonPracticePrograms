#Write a program to swap two numbers without using a third variable.
a=int(input("Enter the value of a:"))
b= int(input("Enter the value of b:"))
a=a+b
b=a-b
a=a-b
print("Value of a is:",a)
print("Value of b is:",b)
print("Value of a is {} Value of b is {}".format(a,b))
print(f"Value of a is :{a}")
print(f"value of b is :{b}")


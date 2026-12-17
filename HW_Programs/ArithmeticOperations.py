#Write a program to calculate the addition, subtraction, multiplication and division of two numbers

a=int(input("Enter the value of a:"))
b= int(input("Enter the value of b:"))
Addition =a+b
subtraction = a-b
multiplication =a*b
division =a/b

print("Result of Addition of a and b is:",Addition)
print("Result of subtraction of a and b is:",subtraction)
print("Result of multiplication of a and b is:",multiplication)
print("Result of division of a and b is:",division)

print("Addition of {} and {} is {}".format(a, b, a+b))
print("subtraction of {} and {} is {}".format(a, b, a-b))
print("multiplication of {} and {} is {}".format(a, b, a*b))
print("division of {} and {} is {}".format(a, b, a/b))
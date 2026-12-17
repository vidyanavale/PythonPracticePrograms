#Write a program to calculate the area and perimeter of a rectangle
#area =l*b
#Perimeter = 2 *(Length + Breadth)

length =int(input("Enter the length of Rectangle:"))
breadth =int(input("Enter the breadth of rectangle:"))
areaOfRectangle=length*breadth
perimeter =2*(length+breadth)

print("Area of Rectangle is:",areaOfRectangle)
print("Perimeter of Rectangle is:",perimeter)

#format function 

print("Area of Rectangle is :{} ".format(areaOfRectangle))

print("Perimeter of Rectangle is :{} ".format(perimeter))

#f-string format
print(f"Area of Rectangle is :{areaOfRectangle}")
print(f"Perimeter of Rectangle is :{perimeter}")
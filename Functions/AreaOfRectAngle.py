#Aacept he length and breadth and calculates the area of rectangle and returns the same. the programs 
# should have well defined inputs and outputs 
#use exception handling to avoid runtime exceptions


print("Area of REctangle")

length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))
def calculate_area(length, breadth):

        area = length * breadth
        return area
result = calculate_area(length, breadth)

print("Area of rectangle:", result)
    


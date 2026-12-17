#Calculate and Display area,diameter,circumference of a cicle Ensure that the output is well formated 
# using the any of the best fit syntax of print() in python

radius=int(input("Enter the radius of circle:"))
areaofCircle=3.14*radius*radius
diameter=2*radius
circumferenceOfCircle=2*3.14*radius
print("Area Of Circle is:",areaofCircle)
print("Diameter of Circle is:",diameter)
print("circumference of Circle:",circumferenceOfCircle)

#F-string 
print(f"Area of Circle is:{areaofCircle}")
print(f"Diameter of Circle is:{diameter}")
print(f"circumference of Circle:{circumferenceOfCircle}")
print("New line Added")
#using round

print("Area of Circle is:",round(areaofCircle,2))
print("Diameter of Circle is:",round(diameter,2))
print("circumference of Circle:",round(circumferenceOfCircle,2))

#using format

print("Area of Circle is {}".format(round(areaofCircle,2)))
print("Diameter of Circle is {}".format(diameter))

print("circumference of Circle: {} ".format(circumferenceOfCircle))
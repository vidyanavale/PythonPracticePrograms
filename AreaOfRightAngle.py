#write the program for right angle triangle ?(0.5 base* height) based on input base and height ensure that the output is printed using the various syntaxes
# of print() in python

height=int(input("enter the height:"))
base=int(input("enter the base:"))
areaOfTriangle=(0.5*height*base)
print("Area of Right Angle Triangle is:",areaOfTriangle)

#comma in print (,)

print("Area of Right Angle Triangle is:",areaOfTriangle)
#using f string

print(f"Area of Right Angle Triangle is {areaOfTriangle}")

#using format

print("Area of Right Angle Triangle is {}".format(areaOfTriangle))
#accept student rollno name and marks of three subject print ALL WITH marks total and average

rollNo=int(input("Enter the RollNo:"))
StudentName=input("Enter the Name of Student:")
EnglishMarks=int(input("Enter the Marks of English:"))
MathsMarks=int(input("Enter the marks of Maths:"))
HindiMarks=int(input("Enter the marks of Hindi:"))
TotalMarks =EnglishMarks+MathsMarks+HindiMarks
averageMarks=TotalMarks/3
print("Roll No:",rollNo,"\n Student Name:",StudentName,"EnglishMarks:",EnglishMarks,"\nMathsMarks:",MathsMarks,"\nHindiMarks:",HindiMarks)
print("Total Marks:",TotalMarks)
print("Average Marks:",averageMarks)



#print methods in python
#using sep-separate
dd=12
mm=12
yy=26
print(dd,mm,yy,sep="/")
#using the end by default \n-new line
print("hello world",end=" ")
print("Hello Python")


#by using comma operator
a=10
b=20
sum=a+b
print("Sum of:",a,"And",b, " is ",sum)

#using + operator string concatination
print("sum of "+str(a)+" and"+str(b)+" is " +str(sum))

#using format specifiers
#%d-int %f-float %s-string
eid=122
eanme="Sakshi"
salary =12122.343
print("Eid=%d")


#format method
#1.positional parameters :accessed by using {index}
rollNo=10
name="Rahul"
print("Roll no {} name={}".format(rollNo,name))

print("Roll no {0} name={1}".format(rollNo,name))

print("Roll no {1} name={0}".format(rollNo,name))

#keyword parameter: given in form of key=value pair. accessed using {key}
print("roll no {rollNo} name={name}".format(rollNo=12,name="Kirti"))

#formatted string mrthod i.e f"()
print(f"RollNo-{rollNo} name={name}")
print(f"{a}+{b}={sum}")
# Accept percentage from user and grade according to 
#""""
# MARKS         grades
# >=90           A
#>=80 and <=90  B
#>=60 and  <80  C
#below 60     D
# 
# """

num=int(input("Enter the number of Marks:"))

if num>=90:
    print("Grade A")
elif num<=90 and num>=80:
    print("Grade B")
elif num<80 and num>=60:
    print("Grade C")

else:
    print("Grade D")
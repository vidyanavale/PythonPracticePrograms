#Write a program to calculate the total marks and percentage of five subjects.

sub1 =int(input ("Enter the marks of Sub1:"))
sub2 =int(input ("Enter the marks of Sub2:"))
sub3 =int(input ("Enter the marks of Sub3:"))
sub4 =int(input ("Enter the marks of Sub4:"))
sub5 =int(input ("Enter the marks of Sub5:"))

totalMarks=sub1+sub2+sub3+sub4+sub5
percentageMarks=(totalMarks/500)*100

print("Total marks of 5 subjects is:",totalMarks)
print("percentage marks is:",percentageMarks)

print(f"Total marks of 5 subjects is:{totalMarks}")
print(f"percentage marks is:{percentageMarks}")

print("Total marks of 5 subjects is{}".format(totalMarks))
print("percentage marks is{}".format(percentageMarks))

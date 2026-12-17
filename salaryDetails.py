#write the python code to calculate the salary details and print the details as below 
# the DA is 5% of salary 
#HRA is 3% of salary,
# #PF-750 ,IT is deducted as 7% of salary
# calculate the Gross = salary + HRA + DA  while the 
#NET Salary = Gross -PF- IT Print output as below
# Employee NAme : ABC
# Designation : Team Lead
# Department : Development
#salary : 50,000
#DA-.. HRA -.. IT-.. PF-.. Net Sslary-..

emp_Name =input("Enter the Employee Name:")
emp_department=input("Enter the Department:")
emp_designation =input("Enter the Designation:")
emp_Basic_salary=float(input("Enter The Basic salary:"))
DA =emp_Basic_salary* 5/100
HRA =emp_Basic_salary * 3/100
PF =emp_Basic_salary - 750
IT = emp_Basic_salary * 7/100
Gross_salary = emp_Basic_salary + HRA + DA
NET_Salary = Gross_salary - PF - IT
print("Employee Name:",emp_Name)
print("Designation:",emp_designation)
print("Departement:",emp_department)
print("Basic Salary: ",emp_Basic_salary)
print("DA -",DA)
print("HRA -",HRA)
print("IT -",IT)
print("Gross -",Gross_salary)
print("NET Salary -",NET_Salary)



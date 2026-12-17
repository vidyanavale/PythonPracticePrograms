#write a program to accept a cost price of a bike and display the road tax to be paid according to following criteria
"""
Cost Pice in RS       TAX
#>100000                15%
>50000 and <100000       10%
<50000                   5%
"""

num=int(input("Enter the Cost price of BIKE:"))

if num>100000:
    print("TAX 15%")
elif num<=100000 and num>=50000:
    print("TAX 10%")
else:
    print("TAX 5%")
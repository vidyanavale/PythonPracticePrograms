from calculator import *

print("menu \n 1.Addition \n 2. Subtraction \n 3. Multipliaction \n4.Division \n5.Square")

ch=int(input("Enter your choice:"))
if(ch==1):
    print("Addition =",add())
elif ch==2:
    print("Subtraction =",sub())
elif ch==3:
    print("Multiplication =",multi())
elif ch==4:
    print("Division =",division())
elif ch==5:
    print("Square =",square())
else:
    print("Invalid choice!!")


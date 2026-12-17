#write a program to print all even numbers between given range

start=int((input("enter the start number")))
end=int(input("enter the Ending number"))

for i in range(start,end+1):
    if i % 2==0:
        print(i,end="\t")


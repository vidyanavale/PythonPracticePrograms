#write a program to check if year is leaf yeAR OR NOT LEAP YEAR

year=int(input("Enter the year:"))

if year % 400 ==0:
    print(f"{year} is leaf year")
elif year % 100 ==0:
    print(f"{year} is not leaf year")

elif year % 4 ==0:
    print(f"{year} is leaf year")

else:
    print(f"{year} is not leaf year")
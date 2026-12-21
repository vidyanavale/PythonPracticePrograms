#Accept the age and gender number of days and display wdges accordingly.

age=int(input("Enter the age:"))
gender=input("Enter the gender(M/F)").upper()
numberofDays=int(input("Enter the number of working days:"))

if age >=18 and age<30:
        if gender == "M":
            wage=700 * numberofDays
            print(f"Total wages is: {wage}")

        elif gender == "F":
            wage = 750* numberofDays
            print(f"Total wages = ₹{wage}")
        else:
             print("Invalid gender")

elif age >=30 and age <=40 :
    if gender == "M":
        wage = 800 * numberofDays
        print(f"Total wages = ₹{wage}")
    elif gender == "F": 
        wage = 850 * numberofDays
        print(f"Total wages = ₹{wage}")
    else: 
         print("Invalid gender")
else:
    print("Not eligible for work")
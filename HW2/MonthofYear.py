# write a program to accept among the 1-12 number from user anddisplay month name and number of days in that month
#eg.1-it is january month and number of 31 days

monthNumber=int(input("Enter the month:"))

if monthNumber == 1:
    print(f"{monthNumber}-It is January and Number of DAYS:31")
elif monthNumber == 2:
    print(f"{monthNumber}-It is February and Number of DAYS:28")
elif monthNumber == 3:
    print(f"{monthNumber}-It is March and Number of DAYS:31")
elif monthNumber == 4:
    print(f"{monthNumber}-It is April and Number of DAYS:30")
elif monthNumber == 5:
    print(f"{monthNumber}-It is May and Number of DAYS:31")
elif monthNumber == 6:
    print(f"{monthNumber}-It is June and Number of DAYS:30")
elif monthNumber == 7:
    print(f"{monthNumber}-It is July and Number of DAYS:31")
elif monthNumber == 8:
    print(f"{monthNumber}-It is August and Number of DAYS:31")
elif monthNumber == 9:
    print(f"{monthNumber}-It is September and Number of DAYS:30")
elif monthNumber == 10:
    print(f"{monthNumber}-It is October and Number of DAYS:31")
elif monthNumber == 11:
    print(f"{monthNumber}-It is November and Number of DAYS:30")
elif monthNumber == 12:
    print(f"{monthNumber}-It is December and Number of DAYS:31")
else:
    print("Enter the valid month")
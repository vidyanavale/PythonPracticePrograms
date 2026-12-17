#Write a program to calculate simple interest.

principalAmount =float(input("Enter the principal Amount:"))
rateOfInterest =float(input("Enter the rate of Interest:"))
time =float(input("Enter the time given:"))

#simpleInterest =(PRT)/100
simpleInterest=(principalAmount*rateOfInterest*time)/100
print("Simple Interest for the given amount is:",simpleInterest)
print(f"Simple Interest for the given amount is:",{simpleInterest})
print("Simple Interest for the given amount is{}".format(simpleInterest))

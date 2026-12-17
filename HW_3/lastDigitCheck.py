# write a program to check if last digit in the two digit input number is even or odd

twoDigitNumber=int(input("Enter the two digit number"))

last_digit=twoDigitNumber % 10

if last_digit % 2 == 0:
    print(f"last digit of given number is {last_digit} :even")
else:
    print(f"last digit of given number is:{last_digit} odd")

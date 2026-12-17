#Write a program to convert Fahrenheit temperature into Celsius


tempInFahrenheit =float(input("Enter the temperature in Fahrenheit:"))

celsius = (tempInFahrenheit - 32) * 5/9
print("Temperature in Celsius is:",celsius)
print(f"Temperature in Celsius is:",{celsius})
print("Temperature in Celsius is:{}".format(celsius))
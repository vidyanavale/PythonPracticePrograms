
string="121"

if string == string[::-1]:

        print("String is palindrome")
else:
        print("string is not palindrome")


str1 = input("Enter a string: ")

rev = ""

for i in str1:
    rev = i + rev
if str1 == rev:

    print(" Entered string is Palindrome")
else:
    print(" string is Not a Palindrome")
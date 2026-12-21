#count the number of non-vowel character it the string


str1 = input("Enter a string: ")

count = 0

for ch in str1:
    if ch.isalpha() and ch.lower() not in "aeiou":
        count += 1

print("Number of non-vowel characters:", count)

#calculate the length of input string without using any built in functions or feature of python

str2=input("Enter the Input string:")
count=0

for ch in str2:
    count += 1
print("Length of string is:",count)

#count the number of words in string without built in functions


str3 = input("Enter the input string to count the words in string:")

count = 0
previous = " "

for ch in str3:
    if ch != " " and previous == " ":
        count += 1

    previous = ch

print("Number of words in a given string is:", count)


"""
#count the number of words in string with functions range and len
str4 =input("Enter the input string to count the words in string:")
count=0

for i in range(len(str4)):
    if str4[i] != " ":
        if i == 0 or str4[i-1] == " ":
            count += 1

print("Number of words:", count) 
"""

#to covert given string into capital letters and vice versa


str5 = input("Enter an input string: ")

result = ""

for ch in str5:
    if ch >= 'a' and ch <='z':
         result += chr(ord(ch) - 32)
    elif ch >= 'A' and ch <= 'Z':
        result += chr(ord(ch) + 32)
    else:
        result += ch
print("Converted string:",result)

#To check whether a given word is present in a list using Python, use the in operator.

words = ["apple", "banana", "mango", "orange", "grapes"]
word=input("Enter the word to chcek is present or not?:")

if word in words:
    print("word is present in a list.")
else:
    print("word is not present in the list.")



words = ["apple", "banana", "mango", "orange", "grapes"]

word = input("Enter a word to search: ")

found = False

for ch in words:
    if ch == word:
        found = True
        break

if found:
    print("Word is present in the list")
else:
    print("Word is not present in the list")

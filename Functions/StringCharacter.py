#Accept a string in any character case and determine the no of words in given input string


def count_words(string):
    words = string.split()
    return len(words)


# Accept input from user
text = input("Enter a string: ")

# Call function
result = count_words(text)

# Display output
print("Number of words:", result)

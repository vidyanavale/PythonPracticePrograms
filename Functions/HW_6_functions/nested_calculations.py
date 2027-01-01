#create a program with nested functions to perform addition calculation as follows:
#define outer function that accepts two parameter a and b
#inside this outer function define an inner function that calculates the sum of a and b 
# finally that outer function should return the resulting value.

def addition(a,b):

    print("I am outer function")
    def calculateSum():
        sum=a+b
    return sum

print("REsult of Addition is:")
    
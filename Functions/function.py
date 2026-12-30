
#void functions with no arguments
#function definition
"""
def greet_user():
    user=input("enter your name:")
    print("Welcome",user)

#function call
greet_user()

#void functions with arguments
def greet_user(user):
    print("Welcome",user)

name=input("Enter your name:")
greet_user(name)

 """

"""
#functions returns value and no arguments
def greet_user():
    name=input("Enter your name:")
    return f"Welcome {name}"
msg=greet_user()
print(msg)

#function with return with argument

def greet_user(user):
    msg=f"Welcome {user}"
    return msg
name=input("Enter your name:")
msg=greet_user(name)
print(msg)

num1=int(input("Enter the number:"))
num2=int(input("Enter the number:"))
num3=int(input("Enter the number:"))

#product of numbers with function 
#Accept 3 numbers from users and calculate its multiplications and return result

def product(num1,num2,num3):

    result=num1*num2*num3
    return result

msg=product(num1,num2,num3)
print("Product of numbers:",msg)


"""
#returning multiple values:
#Accept 3 number from user pass it to function and claculate the total multiplication and average o it

# num1=int(input("Enter the number:"))
# num2=int(input("Enter the number:"))
# num3=int(input("Enter the number:"))

# def operations(num1,num2,num3):
#     total=num1+num2+num3
#     multi=num1*num2*num3
#     average=total/3
#     return total,multi,average

# total,multi,average =operations(num1,num2,num3)
# print("Result of total:",total)
# print("Result of Multiplication:",multi)
# print("Result of average:",average)


# Default Arguments:

# def product(n1,n2=2,n3=4):
#     multi=n1*n2*n3
#     return multi

# res=product(3,2,1)   # n1=3, n2=2,n3=1
# print("product",res)

# res1=product(3,2)      # n1=3, n2=2 n3=4
# print("product",res1)

# res2=product(9)      # n1=9, n2=2 n3=4
# print("product",res2)


# #keyword arguments:
# def product(n1,n2,n3):
#     multi=n1*n2*n3
#     return multi

# res=product(n1=3,n2=2,n3=1)   
# print("product",res)

# res1=product(n3=3,n2=2,n1=5)      
# print("product",res1)

# res2=product(n3=2,n1=8,n2=1)      
# print("product",res2)

 #calculate the sum of elements:

def calculate_sum(*args):
    sum=0
    for i in args:
        sum=sum+i
    return sum

print(calculate_sum(2,4))
print(calculate_sum(2,3,4,6))
print(calculate_sum(2,4,5,9,7))
print(calculate_sum(2,4,6,1))
print(calculate_sum(2,44,67,6767))
print(calculate_sum(2,4))
#print(calculate_sum('4','3'))  #TypeError: unsupported operand type(s) for +: 'int' and 'str'

#keyword arbitary arguments

# def get_info_emp(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key}-{value}") 

# get_info_emp(eid=212,ename="vidya",designation="Developer")
# get_info_emp(eid=222,ename="rachana",designation="Tester",salary=23000)

#mixed Argumnets

def demo(a,b=20, *args,c=30,**kwargs):
    print(a)
    print(b)
    print(args)
    print(c)
    print(kwargs)

demo(10,15,25,35,c=40,x=50,y=60)   #10 15 (25, 35) 40 {'x': 50, 'y': 60}
 

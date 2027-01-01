#nested function: function inside another function is called nested function.

# def outerFunction(firstname,lastname):
#     print("I am outer function")
#     def innerFunction():
#         print(f"Welcome:{firstname}{lastname}")
#     return innerFunction()

# outerFunction("vidya","Gaikwad")


#scope of variables
#local scope
# def myMethod():
#     x=10
#     print("Local X=",x)
#     x+=10
#     print("after modifiaction:",x)

# myMethod(x)
#print(x)  # it showing x is not defined

#enclosing scope:

# def outerFunction():
#     y=100
#     def innerFunction():
#         nonlocal y
#         x=10
#         print("X:",x,"Y",y)
#         y+=10
#         print("after modification y=",y)
#     innerFunction()
# outerFunction()


# #global scope:

# k=200
# def my_function():
#     global k
#     print("k",k)
#     k+=20
#     print("k",k)

# my_function()
# print("k",k)

#closures: maintains the state of variable in the scope

# def outer(x):
#     def inner(y):
#         return x+y
#     return inner
# result=outer(20)
# print(result(6))

#lamda funtion: anonymous function is called lamda functions
# variable = lamda [argument]:expression

#without argument
greet =lambda:print("welcome user")
greet()
#with argument
greet1 =lambda name :print("welcome",name)
greet1("Rubina")

#calculate sum of two numbers
sum= lambda x,y :print(x+y)
sum(10,20)




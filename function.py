# def greet(name):
#     print("hello ",name)
# greet('nivin')
# print(type(greet))

# def total (a,b):
#     print(f"sum = {a+b}")            #sum  of two numbers
# # total(5,10)

# def total (a):
#     print(f"qube of = {a**3}")            
# total(3)


# x = int(input("enter a number :"))
# def odd_even(num):
#     if num % 2==0:
#         print(f" {num} is an even number")                   #odd or even
#     else:
#         print(f" {num} is an odd number")
# odd_even(x)


# t = total(5,10)
# print(type(t))
# print(t)

# def revers(s):
#     print(s[::-1])
# revers('sanika')
# rev = revers('sanika')


# def detailes(name,age):
#     print(f"name :{name}\nage  :{age}")
# detailes("ammu",20)

# def detailes(name,age):
#     print(f"name :{name}\nage  :{age}")
# detailes(20,"ammu")                                #positional argument



# def detailes(name,age):
#     print(f"name :{name}\nage  :{age}")
# detailes(age=20,name="ammu")                                #key word argument


# def detailes(name,age=20):
#     print(f"name :{name}\nage  :{age}")
# # detailes(name="ammu")                                #default  argument
# detailes('nivin',18)


# def total(a,b,c):
#     return(f"sum ={a+b+c}")
# print(total(20,10,5))                   #sum of 5 number

# def total(*args):
#     total = sum(args)               #albetric argument
#     print(total)
# total(10,20)


# def details(**kwargs):
#     for i in kwargs:
#         print(i)

# details(name = "nivin",age = 21,palce = "kkd")

# """factoril of a number"""

# def fact(n):
#     if n ==1:
#         return 1
#     return n*fact(n-1)
# n = int(input("enter a number :"))
# print(fact(n))


"""lamnda function"""
# squre = lambda n: n**2
# print(squre(4))

# area = lambda l,w : l*w
# print(area(10,5))

# s = input("enter a string :")
# to_upper =lambda s:s.upper()
# print(to_upper(s))

# cv = lambda n:"even" if n%2==0 else "odd"
# print(cv(3))

# """largest of 2 number"""
# larg = lambda num1,num2 :f"{num1} is large" if num1 > num2 else "{num2} is largest"
# print(larg(10,7))


# x = [10,20,30,40,50]
# y = x[1:]+x[0]
# print(y)

# def detailes(name: str, age : int) -> str:
#     return f"name: {name.upper()} \nage: {age}"

# print(detailes('nivin',22))


# numbers = [ 10,20,30,40,50 ]

# from functools import reduce

# result = reduce(lambda x, y : x + y, numbers)
# print(result)


# def sq(num1):
#     return num1**2

# result = list(map(sq,numbers ))
# print(result)

# result = list(map(lambda x : x**2,numbers))
# print(result)

# result = list(filter(lambda x : x>25, numbers))
# print(result)


#decrator
# def my_warpper(func):
#     def wrapper(*arges,**kwrgs):
#         print("fucnction executed started")
#         result =func(*args,**kwargs)



# """notes"""

# #1
# def company():
#     print("welocome to python full stack")
# company()

# ##2
# def greet(name):
#     print("course name is",name)
# greet(name="python fullstack")
# greet(name="data structure")
# greet(name="dbms")

# #3
# def greet(*args):
#     for r in args:
#         print(r)
# greet("1=clean the desk", "2=after use tern off the switch", "3=no food and drinkes")
# #4
# def student_infom(name):
#     print("hello",name,"welcome to python class")

# n = input("Enter your name:")
# student_infom(name=n)

# #5
# def add_two(a,b):
#     print(f"the sum is={a+b}")
# n = int(input("enter a number :"))
# n2 = int(input("enter the second number :"))
# add_two(a=n,b=n2)
# ##6
# def add_two(a,b,c):
#     print(f"the multiply is={a*b*c}")
# n =  int(input("enter the first number :"))
# n2 = int(input("enter the second number :"))
# n3 = int(input("enter the third number :"))
# add_two(a=n,b=n2,c=n3)

# #7
# def even(*args):
#     # print("the even number is")
#     for i in args:
#         if i%2==0:
#             print("EVEN",True)
#         else:
#             print("EVEN",False)
# even(1,3,5)

##8
# def squre(a):
#     print("the squre is",a**2)
# n = int(input("enter the number :"))
# a = n
# squre(a)

##9
# def qube(a):
#     print("the qube is =",a**3)
# n = int(input("enter the number :"))
# a = n
# qube(a)

##10
def name(first_name,last_name):
    print(f"the full name is :{first_name} {last_name}")
n=input("enter the fist name:") 
n2=input("enter the second name :")
name(n,n2)


    


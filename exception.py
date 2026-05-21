# n = input("enter youer age :")
# try:                #error varan chance ull programm
    
#     print(n+10)
# except:              #erorr entan enn parnj kodukkan
#     print("type error...")
#     print(int(n)+10)




# try:
#     file=open("testfile.txt")
# except:
#     print("file not found ")
# print("say hello")


# try:
#     age=int(input("enter your age:"))
#     if age <0:
#         print("negative number")
# except:
#     print("this is -value")
#     print("enter properly")


# try:
#     x = int(input("enter youer age :"))
#     print(x+20)
# except Exception as e:
#     print(f"An expetion occured,{e}.please enter a number..")
# else:
#     print("operation done")
# finally:
#     print("expetion completed")



# x = 10
# y = 2

# try:
#     print(x/y)
# except Exception as e:   #expection ennath entghan error enn ariyillel general ayit kodukunnathan 
#     print(e)              #expection vlikumbol as e or enthelum vilikkanm

# else:
#     print("there is no expection in try block..") #try blockil 100% success ayal mathramey else block work avum 

# finally:
#     print("the block of code that must run..") # fanallyil thett anelum sheri anelum run avum(compalsary ayit kodukkunna code aan)

# try:
#     x = int(input("enter a number:"))
#     y = int(input("enter a number:"))
#     print("the sum is :" x+y )
# except Exception as a:
#     print("a")

# ...................")


# try:
#     result = "20"+4
# except TypeError as a:
#     print(a)
# try:
#     lis = [1,2,3,4]
#     lis[5]=49
# except IndexError as e:
#     print(e)

# try:
#     x=input("press ctrl+c")
#     print(x)
# except KeyboardInterrupt as e:
#     print(e)
# print("......


# try:
#     x = int(input("enter a number :"))
#     y = int(input("enter a number :"))
#     print(x/y)
# except ValueError as e:
#     print("please enter only numbers ")
# except ZeroDivisionError as e :
#     print("divition by zero error")
# except Exception as e:
#     print("an error occured .",e)    



# age=int(input("enter your age:"))
# if age <0:
#     raise ValueError("agr cannot be negative")
#     print("valid age")



# age=int(input("enter your age:"))
# if age <18:
#         raise ValueError("you are not eligible")

# else:
#         print("you are eligible")       
# 


# name = input("enter youer name :")
# if name =="":
#     raise ValueError("name cant be empty....")
# print("value inserted")



# class InvalidSalaryError(Exception):
#     pass

# class AgeError(Exception):
#     pass

# class SayanaBday(Exception):
#     pass


# s_day = "25"
# s_month = "may"

# if s_day == "25" and s_month == "may":
#     raise SayanaBday("its bday time")



# class MarkError(Exception):
#     pass
# try:
#      marks = int(input("enter the mark :"))
#      if marks >100:
#           raise MarkError("mark cannot be  exceed")
# except MarkError as e:
#      print("error :",e)
# print("cheking..")

# try:
#     x = int("abc")
# except ValueError:
#     raise TypeError("converstion faild-wrong type")


# class StockErorr(Exception):
#     pass
# stock = int(input("enter youer order number :"))
# if stock <0:
#     raise StockErorr("out of stock")

# elif stock ==0:
#     print("not allowed zero order")

# else:
#     print("order conformed")





##___________assertion_____________
# age = -1
# assert age >=0,"age cannot be negative"


# def square_root(x):
#     assert x >=0,"input must be negative"
#     return x**0.5

# print(square_root(-4))


# try:
#     shop =  int(input("enter youer amount :"))
#     assert shop>=1000 ,"minimum spend 1000"
# except AssertionError as e:
#     print(e)

# items = []
# assert len(items)>0,"list should not be empty"

# for i in range(11):
#     assert i <10
#     print(i)



# try:
#     num1 =float(int(input("enter the first number :")))
#     num2 =float(int(input("enter the second number number :")))


#_________notes__________________
#     print("_____Choose operation_____")
#     print("1.Addtion")
#     print("2.Substraction")
#     print("3.Multiplication")
#     print("4.Divition")
#     choice = int(input("enter the choice(1-4)`:"))
#     if choice ==1:
#         print("answer is =", num1+num2)
#     elif choice ==2:
#         print("answer is =", num1-num2)
#     elif choice ==3:
#         print("answer is =", num1*num2)
#     elif choice ==4:
#         print("answer is =", num1/num2)
#     else:

#         print("invalid choice")

# except ZeroDivisionError:
#     print("Erorr :zero divition is not allowed")

# except ValueError:
#     print("enter valid numbers")

        

# try:
#     mark = float(int(input("enter youer mark :")))
#     if mark >95:
#         print("A+")
#     elif mark <95:
#         print("A")
#     elif mark <80:
#         print("B+")


# 
# except:

# __________________1___________
# class Student:
#     def __init__(self,name,age,course):
#         self.Name = name
#         self.Age = age
#         self.Course = course

#     def get_details(self):
#         print(f" Student Details \n Student name :{self.Name}\n Student age :{self.Age}\n Student Course :{self.Course}")

# nivin = Student("nivin",21,"python")
# nivin.get_details()
        
# _________2__________
# class Employee:
#     def __init__(self,name,Salary):
#         self.Salary = Salary
#         self.Name = name
#     def get_details(self):
#         print(f"Employee Details is \n name is :{self.Name} \n Monthly Salary is :{self.Salary}\n Yearly Salary is :{self.Salary*12}")
    
# sanika = Employee("sanika",30000)
# sanika.get_details()

# _________________paerametrized construtor_______________

# class Student:
#     def __init__(self,name,age):
#         self.Name = name
#         self.Age = age

#     def get_details(self):
#         print(f"Details is \n Name is :{self.Name} \n Age is  :{self.Age}")

# a = Student("nivin",22)
# a.get_details()

#_________________default constuctor________________
# class Student:
#     def __init__(self,name,age):
#         self.Name = name
#         self.Age = age

#     def get_details(self):
#         print(f"Details is \n Name is :{self.Name} \n Age is  :{self.Age}")
# a = Student(name="nivin",age=22)
# a.get_details()
# _______________________________________________________
# class Bank:
#     Bank = "SBI"
#     def __init__(self,Account_num,Balance):
#         self.Account_number = Account_num
#         self.Balance = Balance

#     def Display(self):
#         masked = "XXXX"+self.Account_number[-4:]
#         print("Account number:",masked)
#         print("Balance :",self.Balance)
        
# a = Bank("56277890142",10000)
# a.Display()






# # class College:
# #     college_name="sreenivas"  #attributes

# #     def placement(self):
# #         print("200%placement assist")

# #     def managmet(self):
# #         print("best one in india")


# # c2 = College()   #c2 object
# # c3 = College()


# # """access atributes using object"""
# # print(c2.college_name)
# # c2.placement()

# # c3.managmet()

# # c3.placement()


# # class Car:
# #     brand_name = "BMW"   #class atribute
# #     owner = "Nivin"

# #     def __init__(self,edition_name,price,milage):
# #         self.e_name =edition_name
# #         self.price = price
# #         self.milage = milage

    
# # m2 = Car('m2 sports',4000000,25)
# # m5 = Car('M5',3800000,10)
# # print(m2.brand_name)
# # print(m5.brand_name)
# # print(m2.owner)
# # print(m5.owner)

# # print(m2.e_name)
# # print(m5.e_name)
# # print(m2.price)
# # print(m5.price)

# # class Student:
# #     college_name = "quest"
# #     student_name = "nivin"

# #     def __init__(self,clss,id,branch):
# #         self.clss = clss
# #         self.id = id
# #         self.branch = branch

# #     def get_details(self):
# #         print(f" id :{self.clss}\n Name :{self.student_name}\n Branch :{self.branch}")
# # nivin = Student("CT","110","python")
# # sanika = Student("CT","102","python")
# # nivin.get_details()
# # sanika.get_details()
    


# # class Animal:
# #     region = "india"
# #     def __init__(self,breed,name,age):
# #         print("constructor created.........")
# #         self.breed = breed
# #         self.name = name             #instance atributes
# #         self.age = age

    
# #     def  get_deatils(self):
# #         print(f"region :{self.region}\nbreed :{self.breed}\nname :{self.name}\nage :{self.age}")

# # dog = Animal("german","arjun",3)
# # cat = Animal("persain","lilly",2)

# # dog.name = "rossy"
# # cat.age = 5

# # Animal.region = "lendon"
# # dog.region = "china"

# # dog.get_deatils()
# # cat.get_deatils()

# # # del cat
# # # cat.get_details()

# # del dog.age
# # dog.get_deatils()
##_________________________bank_________________________
class Bank:
      Bank_name ="SBI"
      def __init__(self,account_number,IFSC_CODE,hodler_name,Balance):
          print("account created....")
          self.account=account_number
          self.IFSc=IFSC_CODE
          self.holder=hodler_name
          self._Balance = Balance
      def get_deatils(self):
          print(f"...........{Bank.Bank_name}..............\nACCOUNT NUMBER :{self.account}\nIFSC CODE :{self.IFSc}\n Holder name :{self.holder}  Balance :{self._Balance}")

      def get__Balance(self):
          print(f"youer current balance is INR{self._Balance}")

      def deposite(self,amount):
          self._Balance+=amount
          print(f"INR :{amount} credited to youer account,current  balance INR :{self._Balance}")


      def withdraw(self,amount):
          if self._Balance<amount:
              print("insuffient Balance...")
          self._Balance -= amount
          print(f"INR {amount}debited form youer account .Current is INR{self._Balance}")






      def __del__(self):
          print("object deleted")


Sanika = Bank(4535781180,"SBI0057","Sanika sumesh",4000)
Sanika.get_deatils()
Sanika.get__Balance
Sanika.deposite(1000000)
Sanika.deposite(500)
Sanika.withdraw(100000000)
# print(getattr(Sanika,'Balance'))
print(hasattr(Sanika,'IFSC'))
# setattr(Sanika,"balance",50000)
# delattr(Sanika,"balance")
# nidhu.get_deatils()
# nidhu.deposite(1000)
# nidhu.withdraw(7000)

# """inhetance"""

# class parent:
#     def parent(self,job):
#         self.job=job
#     def  work (self):
#         print("software engineer")
# # class child(parent):
#     pass
# c=child("ai engineer")
# c.work()



# class Animal:
#    # # # nidhu = Bank(25435567,"SBOI56","fathima nidha",7000)
#  def run(self):
#         print("running")

#     def sleep(self):
#         print("sleeping")

# class Tiger(Animal):
#     def eat(self):
#         print("eating")

#     def run(self):
#         # print("Running")
#         return super().run()
# baby_tiger = Tiger()
# baby_tiger.run()
# baby_tiger.sleep()


# multiple inheritance

# class Grandparent:
#     def job(self):
#         print("farming")
    
# class parent(Grandparent):
#     def job(self):
#         return super().job()
        
        

# # class Child(parent):
# #     def job(self):
# #         return super().job()

# # sanika = Child()
# # sanika.job()




# class Games:
#     def football(self):
#         print("messi")
    
# class cares(Games):
#     def dodge(self):
        # print("milage 3")
# class bike(cares):
#     def pulser(self):
#         print("milage 40")   

# nivin = bike()
# nivin.pulser()
# nivin.football()
# nivin.dodge()


#multiple inhertance

# class SportsPerson:
#     def action(self):
#         print("plays football")

# class musician:
#     def action(self):
#         print("plays guitar")
# class student(musician,SportsPerson):
#     def study(self):
#         print("studis in collage")

# sanika = student()
# sanika.study()
# sanika.action()
# print(student.mro())


##Hierarical inhertiance

# class Shape:
#     def color(self):
#         print("All shape have a color")

# class circle(Shape):
#     def area(self,r):
#         print("circle area",3.14*r**2)

# class Rectangle(Shape):
#     def area(self,l,b):
#         print("ractangle area :",l*b)

# c = circle()
# r = Rectangle()
# c.color  
# c.area(5)
# r.color
# r.area(4,6)

##hybrid inhertiance

# class vehicle:
#     def Fuel_type(self):
#         print("vehicle use some fuel type ")

# class car(vehicle):
#     def wheels(self):
#         print("car has four veehles")

# class motorcycle(vehicle):
#     def wheels(self):
#         print("mc has 2 wheels")

# class Ev_car(car):
#     def battery(self):
#         print('electric car use lithiyam battery')

# class Ev_bike(motorcycle):
#     def battery(self):
#         print("ev bike use litiyam batter")

# ec = Ev_car()
# em = Ev_bike()

# ec.Fuel_type()
# ec.wheels()
# ec.battery()
# print("-------------------")
# em.Fuel_type()
# em.wheels()
# em.battery()

"""over loading"""

##__________operator overloading__________________
# def add(a,b):
#     return a+b

# print(add(2,3))
# print(add("nivin", " kumar"))

# def add(a,b):
#     return a*b

# print(add(2,3))
# print(add("nivin ", 3))


## ______________method overriding_________________

# class vehicle:
#     def drive(self):
#         print("can drive smoothly")

# class car(vehicle):
#     def drive(self):
#         print("ultra smooth drive")
#         super().drive()

# toyota = car()
# toyota.drive()



# class Rectangle:
#     def area(self,l,b):
#         self.length=l
#         self.width=b
#         print("ractangle area :",l*b)
#     def perimeter(self,l,b):
#         print("perimeter :",2* l+b)
# obj = Rectangle ()
# obj.area(4,6)
# obj.perimeter (5,6)


# class Company:
#     company_name = "microsoft"
#     def __init__(self,E_name):
#         self.Employeename = E_name
    
# obj = Company("nivin")
# print(obj.company_name)
# print(obj.Employeename)


# class Animal:
#     def speak(self):
#         print("speeking")

# obj = Animal
# obj.speak

# n1 = 10
# n2 = 0
# print(n1/n2)
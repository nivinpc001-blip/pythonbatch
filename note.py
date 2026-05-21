# # for loop 
# # i=1
# # for i in range (0,11,2):
# #     print(i)

# #while loop
# # i = 1
# # while i
# #     print(i)
    


# # i = 10
# # while i >0:
# #     print(i)
# #     i -=1

# # i = 20
# # while i >0:
# #     print(i)
# #     i -=1

# # for i in range( 1,11):
# #     print(i**2)

# # for i in range (10,60,10):
# #     print(i)
    
# # i = 20
# # while i >0:
# #     print(i)
# #     i -=2
# # for loop
# # total=0
# # for num in range(11):
# #     total += num
# #     print(total)
    
# #sum first 10 numbers in while lopp
# # num = 0
# # total = 0
# # while num <= 10:
# #     total += num
# #     print(total)
# #     num+=1

# # number = int(input("enter a number :"))

# # for i in range(1,11):
# #     print(f'{i} * {number} = {i * number}')

# # num = int(input("enter a number :"))
# # i = 1
# # while i <=10:
# #     print(f'{i} * {num} = {i*num}')
# #     i+=1

# # num = int(input("enter a number :"))
# # num = int(input('enter a number ='))
# # x = 1
# # while x <= num:
# #     if num  % x ==0:
# #         print('not prime')
# #         break
# #     else:
# #         print('prime')
# #     x += 1




# # num = int(input("Wnter a number to check prime or not:"))

# # for i in range(2,num):
# #     if num % i == 0:
# #         print('not prime')
# #         break
# #     else:
# #         print('Prime')
# #         break

# # num =int(input("enter a number:"))
# # i = 3
# # while i <= num - 1:
# #     if num % i == 0:
# #         print("not prime")
# #         break
# #     i += 1
# # else:
# #     print("prime")

# # for i in range(0,11,2):
# #     print(i)

# #prime no in for loop
# # num = int(input("enter a number :"))
# # for i in range(2,num):
# #     if num % i ==0:
# #         print("not prime ")
# #         break
# # else:
# #     print('prime number')
# #
# # 
# # 1 to n numberes
# # num = int(input("enter a number:"))
# # for num in range(1,num):
# #     print(num)
# #
# # 
# # factorial of a number
# # num = int(input("enter a number:"))
# # factorial = 1
# # if num==1:
# #     print(num)
# # else:
# #     for num in range(1,num+1):
# #         factorial *=num

# # print(factorial)     

# #factorial in while loop

# # num = int(input("enter a number:"))
# # fact = 1
# # i = 1
# # while i<= num: # 12345
# #     fact *= i
# #     i +=1
# # print(fact)

# # number = int(input("enter a number :"))
# # a = 0
# # b = 1
# # while a<= number:
# #     a,b = b, a+b
# #     print(a)
# #
# # revers
# #  string = "nivin"
# # rev = ""
# # for i in range(len(string)):
# #     rev = string[i]+rev
# # print(rev)


# # in while
# # name = "quest"
# # rev =""
# # i = len(name)-1 
# # while i>=0:
# #     rev+=name[i]
# #     i-=1
# #     print(rev)



# # # integer reverse
# # num = int(input("enter a number :"))
# # rev = 0

# # while num > 0:
# #     rev = rev * 10 + (num % 10)
# #     num //= 10

# # print(rev)

# # pattern peinting

# # row = int(input("enter the number of rowes :"))
# # for x in range(1,row+1):
# #         for y in range(1,x):
# #                 print("++ ",end="")
# #         print()

# # in while loop
# # row = int(input("enter the number of rows: "))

# # x = 1
# # while x <= row:
# #     y = 1
# #     while y < x:
# #         print("++ ", end="")
# #         y += 1
# #     print()
# #     x += 1
# # (even numbers )
# # number = int(input("enter a number :"))
# # for i in range (1,number):
# #      if i %2==0:
# #           print(i)

# #(factorial)
# # num = int(input("enter a number :"))
# # fact = 1
# # i = 1
# # while i <=num:
# #     fact = fact*i
# #     print(fact)
# #     i+=1
# #(for loop)
# # num = int(input("enter a number :"))
# # fact = 1
# # for i in range(1,num+1):
# #     fact*=i
# # print(f"factorial is {fact}")

# # (count digit in a number )
# # number = int(input("enter a number :"))
# # temp = abs(number)#abs (-value)
# # count = 1
# # while temp>0:
# #     temp//=10
# #     count+=1
# # print(count)

# #(palindrom)
# # number = int(input("enter a number :"))
# # temp = number
# # rev = 0
# # while temp >0:
# #     rem=temp%10
# #     rev= rev*10+rem
# #     temp//=10
# # print(rev)

# # #(palindrom or not)
# # if number == rev:
# #     print(f'{number} is palindrom')
# # else:
# #     print(f'{number} is not palindrom')

# # pattern print
# # row = int(input("enter the number of rows: "))
# # x = 1
# # count = 0
# # while x <row:
# #     y =0
# #     while y <= x:
# #         print(x , end=" ")
# #         y += 1
# #     print()
# #     x += 1

# #for loop

# # count = 1
# # for i in range(6):
# #     for j in range(i):
# #         print(count ,end=" ")
# #         count +=1
# #     print()


# # armstrong number
# # number = (input("enter a number :"))
# # temp = number
# # power = len(str(number))
# # sum_of_power = 0
# # while temp>0:
# #     digit = temp% 10
# #     sum_of_power=sum_of_power + digit**power
# #     temp//=10
# # if sum_of_power == number:
# #     print(f"{number} is armstrong  number")
# # else:
# #     print(f"{number} is not an armstrong  number")


# # swaping

# # a = 10
# # b = 20
# # # print("values of and befor swaping",a,b)
# # # temp = a
# # # a = b
# # # b = temp
# # # print("values of after swaping ",a,b)

# # # or
# # a,b=b,a
# # print(a,b)


# # FIBANOCCI SERIES
# # n = int(input("Enter number of terms: "))

# # a = 0
# # b = 1
# # count = 0

# # while count < n:
# #     print(a ,end=" ")
# #     c = a + b
# #     a = b
# #     b = c
# #     count += 1

# # # or

# # limit = int(input("enter a number :"))
# # a = 0
# # b = 1

# # if limit <=0:
# #     print("enter a positive number")
# # else:
# #     print(a, b, end='  ')
# #     for i in range(1,limit):
# #         c = a+b
# #         print(c, end = '')
# #         a=b
# #         b=c

# #pattern printing

# # row = 5
# # for x in range(6):
# #     for y in range (x):
# #         print(row , end=" ")
# #         row +=5
# #     print()

# # n = 5
# # for i in range(n,0,-1):
# #     for j in range(i):
# #         print("* ",end=" ")
# #     print()

# #squre pattern

# # n = 4
# # for i in range(0,n):
# #     for j in range(0,n):
# #         print("* ",end=" ")
# #     print()

# # name = "nivin"
# # for char in name:
# #     print(char,end="  ")


# # name = " hello world "
# # char=0
# # i = len(name)
# # print(name)
# # print(len(name))
# # for char in name:
# #     print(char,end=[2])


# # while char < i:#while loop
# #     print(name[char])
# #     char +=1

# # for char in range(len(name)):
# #     print(name[char])

# # indexing(stringes)
# # address= "quest calicut"
# # print(address [4])
# # print(address [7])
# # print(address [-8])
# # print(address [-3])

# # string slicing
# # _______________________
# # Name= "navaneetha"
# # print(Name[4:11])

# # revers
# # Name= "navaneetha"
# # print(Name[-2:-5:])#work avilla

# ##index number printing(imp)
# # Name=input("enter a name :")
# # for index,i in enumerate(Name):
# #     print(index,i,end="")



# #case convertion metheds
# #________________________
# # place = "perambra"
# # print(dir(place))#in bult method kaanan
# # print(place.upper())  #capital
# # print(place.lower())  #small
# # print(place.title())  #first letter capital
# # print(place.capitalize())  #first letter mathrm capital akkan
# # print(place.swapcase()) #opposit case capital=small,small = capital
# # ____________________________
# # finding methedes
# # name = "nivin mohan 2004"
# # # print(name.find('i'))
# # print(name.rfind('2'))
# # # print(name.rfind('2004'))

# # print(name.rindex('n'))
# # print(name.count('i'))

# #encoding and by coding
# #encoded text
# # text = 'python'
# # encoded_text = text.encode()
# # print(encoded_text)
# # #decoded text
# # decoded_text= encoded_text.decode()
# # print(decoded_text)

# # len illand 
# # name = "qwertyu"
# # count = 0
# # for char in name:
# #     count+=1
# # print(count)

# #duplicate



# # for i in range(1,6):
# #     print("*" *i)

# # i= 1
# # while i <=10:
# #     print("*"*i)
# #     i=i+1


# # name = "bivin"
# # f=name[0],name[-1]
# # print(f)

# # s = "hello welcome programmers"
# # f = s.split()
# # s1 =f[1]+f[-1]+f[0]
# # print(s1)

# # reversing
# # string = "hello programmers"
# # s1 = string.split()
# # rev = s1[0][::-1]+s1[1][::-1]
# # print(rev)

# # indexing and value
# # # for index,value in enumerate(s):
# #     print(index,value,end=" ")

# # s = "sample string"
# # for char in range(len(s)):
# #     print(s[char],end=" ")

# #----------------------------------------
# #(qes 1)
# # s = "nivin mohan"
# # print(s[0],s[-1])
# #-----------------------
# #(qes 2)
# # text = "PYTHON_FULLSTACK"
# # s1 = text[0:6]
# # s2 = text[11:16]
# # print(s1,s2)
# # ------------------------
# #(qes 3)
# # string = "meppadi"
# # print(string[::-1])
# # -----------------------
# #(qes 4)
# # name = "INTERVIEW PREP"
# # letters = list(name)
# # new_letters = letters[::2]
# # result = " ".join(new_letters)
# # print(result)
# # ----------------------------
# #(qes 5)
# # name = input("enter youer name:")
# # print(name[0])
# # print(name[-1])
# # if name[0].lower()==name[-1].upper():
# #     print("same")
# # else:
# #     print('not same')
# # ----------------------------------
# # (qes 7)
# # name = "Nivin"
# # if len(name) > 1:
# #     new_name = name[0].swapcase() + name[1:-1] + name[-1].swapcase()
# # else:
# #     new_name = name.swapcase()

# # print("Output:", new_name)
# # ----------------------------------
# # (qes 41)
# # passw = input("enter youer password :")
# # if len(passw)<8:
# #     print("passwored must be 8 character")
# # else:
# #     upper = False
# #     lower = False
# #     specail = False
# #     digit = False
# #     for char in passw:
# #         if char.isupper():
# #             upper= True
# #         elif char.islower():
# #             lower= True
# #         elif char.isdigit():
# #             digit=True
# #     else:
# #         specail=True
# #     if  upper and lower and specail and digit:
# #         print("valid password")
# #     else:
# #         print("invalid password")



# # s = ["Sanika","Nivin","ziya","sayana","Nidha","Navaneetha"]
# # s.sort()
# # print(s)

# # list1 = [1,2,3,4,5,6,7,8,9,10]
# # even = []
# # for num in list1:
# #     if num%2==0:
# #         even.append(num)
# # print(even)

# # num = [1,2,3,4,5,7,9,11,15,21,19,27,35]
# # s2 = []


# # for i in num:
# #     if i%2==0:
# #         s2.append(i)
# # print(s2)

# #singile list comperhention
#     # s2=[i for i in num if i %2==0]
# # print(s2)

# # fruits=["apple","mango","kivi","apple","orange"]
# # new_list=[char for char in fruits if char.startswith('a')]
# # print(new_list)


# # s=[x for x in range(1,21,2) ]
# # print(s)

# # list1=[1,2,3,4,5,16,47,9]
# # nums=[i for i in list1 if i%3==0]
# # print(nums)

# # n= [18,15,22,30,37,5]
# # add = [i+5 for i in n]
# # print(add)

# # fruits=["apple","mango","kivi","apple","orange"]
# # upper1 = [char.upper() for char in fruits]
# # print(upper1)

# # user = input("enter a string :")
# # vowel =[i for i in user if i in"AEIOUaeiou"]
# # print(vowel)

# # s = [i**3 for i in range(1,11)]
# # print(s)

# # fruits=["apple","mango","kivi","apple","orange"]
# # s = [len (i)  for i in fruits  ]
# # print(s)


# # o/p[30,10,20,40,50]#enghana varanam
# # n = [10,20,30,40,50]
# # # n.remove(30)
# # # n.insert(0,30)
# # # print(n)
# # s=[n[2]]+n[0:2]+n[3:]
# # print(s)


# # squre or qube
# # for i in range(1,11):
# #     if i % 2 == 0:
# #         print(i,"=",i**2)
# #     else:
# #         print(i,"=",i**3)

# # n = [1,2,3,4,5,6,7,8,9,10]
# # new = [i**2 if i %2==0 else i**3 for i in n ]
# # print(new)

# # n =[1,10,34,54,9,8 ,100,100,105]
# # n.remove(max(n))
# # print(f"second largest is",max(n))
# #==================================================================================================
# #==================dictnory===========================================================
# # company = {1 : 'quest',10.5 :'google','name':'microsoft',(1,2,3):'amazone'}
# # # print(company)
# # # print(company[(1,2,3)])

# # for key,values in company.items():
# #     print(key,values)

# # company['year'] = 1928
# # # print(company)

# # company.update({'place':'tvm','head':'nivin'})
# # # print(company)
# # print(company.get('head'))

# # details = {
# #     'person':{'name':'nidha','place':'ksd'},

# #     'person2':{'name':'ziya','place':'tvm'},
# # }
# # # print(details['person2']['place'])
# # # company['brance']="ktm"
# # # print(company)
# # company.update({'branch':'data','head':'sayana'})
# # print(company)

# # details =  {'name':'nivin','age':25,'city':'calicut'}
# # del details['age']                 #specifed ayit parnjilklel mothom delt avum
# # # print(details)
# # c = details.pop('age','that is del')
# # print(c)
# # print(details)
# # details.popitem()
# # print(details)                     #last index key value remove avum


# # details.clear()
# # print(details)                 #dic clear cheyyan


# # person =  {'name':'nivin','age':25,'city':'calicut'}
# # # c= details.copy()
# # # print(c)
# # # c['name'] = 'ziya'           #changeing key
# # # print(c)

# # # print(person.keys())            #list ayirikum kittuva
# # # print(person.values())            #""
# # # print(person.items())             #tuple 

# # # for key,value in person.items():    
# # #     print(key,value)

# # p = person.fromkeys(['name','age','city'])
# # print(p)


# # p1 = person.fromkeys(['name','age','city'],'unkown')
# # print(p1)

# # p1.setdefault('trainer','sreeraj')         #alredy Ulla key value aan koduthathenkil mattam onnum sambvikilla
# #                                               #pakram illatha value koduthal update avum
# # print(p1)

# # """dictnory comperihenstion"""

# # square = {x : x**2 for x in range(1,11) if x%2==0}
# # print(square)

# # l = ['sayana','navaneetha','ziya','nidha','sanika','nivin','haifa']
# # l1 = {name :len(name) for name in l}
# # # print(l1)

# # n = {key :value for key,value in l1.items() if key.startswith('n')}
# # print(n)


# # dict1={'a':1,'b':2,'c':3,'d':4}
# # dict3={ value : key for key,value in dict1.items()}
# # print(dict3)

# # student = ["nivin","ziya","navaneetha","ammu"]
# # marks = [85,90,95,80]

# # # total = {student[i] : marks[i] for i in range(len(student))}
# # # print(total)

# # stud_mark = dict(zip(student,marks))          # zip importent 
# # print(stud_mark)



# # n = {1,2,3,4,5}
# # s = 0
# # for i in range(1,6):
# #     s = s+i
# # print(s)

# # i = 1
# # s = 0
# # while i<5:
# #     s=+i
# #     i=+1
# # print(s)

# # name = ["nivin",'mt']
# # name[1]= 'hello'
# # print(name)

# # n = [1,2,3,4,5]
# # for i in n:
# #     print(i)


# # s1 = ["nivin ","molu",]
# # count = 0
# # for i in s1:                     #len use cheyyathey len kanuka
# #     count +=1
# # print(count)


# # l1 = [1,2,34,46,67,89,4,6]
# # max_value= max (l1)
# # minimum_value = min (l1)                    #max &min value
# # print("max value:",max_value)
# # print("minimum:",minimum_value)

# # r1 = [1,2,3,4,5,'nivin']
# # r2  = 5
# # new_list = []
# # for i in r1:
# #     if i !=r2:
# #         new_list.append(i)
# # print(new_list)

# # new = ["a",'c','e','b']
# # new.sort()
# # print(new)

# # t1 = (1,1.5,"abcd",[1],)
# # print(t1)

# # n = (5)
# # n1 = (5,)
# # print(type(n),)
# # print(type(n1))


# # t = (1,2,3,4,5,6)
# # print(t[-1])

# # t2 = ("python",[10,20,30],(5,15,25))
# # print(t2[1][1])

# # sample = ('nivin','calicut','sreeraj','sanika')
# # print('Sreeraj' in sample)

# # t1 =(10,20,30,40,50)
# # *a,b,c = t1
# # print(a)             #unpacking
# # print(b)
# # print(c)


# # t = (1,2,[3,4])
# # t1 = list(t)
# # print(t1)
# # t1[2][0] = 30
# # print(t1)
# # t = tuple(t1)
# # print(t)

# # t1 = (1,2,3,4,5)
# # t2 = (6,7,8,9,10)
# # t3 = t1 + t2
# # print(t3)

# # t = (0,)
# # print(t*10)

# # t1 = (1,2,3,4,5)
# # t2 = ('a','b','c','d')
# # t3 = t1
# # t1 = t2
# # t2 = t3
# # print(t1)
# # print(t2)

# # t = (1,2,3,4,5)
# # t1 = list(t)
# # t1.append(6)
# # print(t1)
# # t = tuple(t1)
# # print(t)

# # t = (1,2,3,4,5)
# # t1 = list(t)
# # t1.remove(3)
# # t= tuple(t1)
# # print(t)

# # t = (1,2,3,4,5,6)
# # print(t[::-1])

# # tpl = ("nivin mohan")
# # for index,i in enumerate(tpl):
# #     print(index,i)


# # t1 = (1,2,34,5,67,78,0,67)
# # t2 = list(t1)


# # d = ({"laptop":'asus',"model":"windows 11","price":35000})
# # print(d["laptop"])
# # d1 = dict()
# # print(type(d1))
# # d.update({"processr":"i7","price":40000})
# # d.update({"price":4000})
# # print(d)
# # print(len(d))
# # d.pop(1)
# # print(d)
# # d.keys()
# # print(d)


# # s = input("enter a string :")
# # rev = s[::-1]
# # if s == rev:
# #     print("palindrom")
# # else:
# #     print("not palindrom")

# # length = (int(input("enter the length of the room :")))
# # width = (int(input("enter the width of the room :")))
# # area = length*width
# # print(f"the area of room :{area}")

# # num = int(input("enter a number :"))
# # if num > 1:
# #     for i in range(2,num):
# #         if num% i==0:
# #             print("not a prime number ")
# #             break
# #         else:
# #             print("it is prime number")
# # else:
#     # ("not prime number")

# # text = input("enter a name")
# # rev = ""
# # for i in text:
# #     rev =i+rev
# # print(rev)

# # n = int(input('enter a number :'))
# # if n >1:
# #     for i in range (2,n):
# #         if n% i==0:
# #             print("not prime")
# #             break
# #         else:
# #             print("prime number")
# # else:
#     # ()

# # a = int(input("enter a number :"))
# # b = int(input("enter a number :"))
# # c = int(input("enter a number :"))
# # if a >=b and a >=c:
# #     print("largest is ",a)
# # elif b>=a and b>=c:
# #     print("largest is ",b) 
# # else:
# #     print("largest is ",c)


# # number = int(input("enter a number:"))
# # if number >0:
# #     print("number is positve")
# # elif number < 0:
# #     print("negatve number")
# # else:
# #     print("zero")


# num = int(input("enter a number :"))
# for i in range(1,11):
#     print(num,'x',i,'=',num*i)



# num = int(input("enter a number :"))
# fact = 1
# for i in range(1,num+1):
#     fact=fact*i
#     print(fact)

# # # num = int(input("enter a number :"))
# # sum = 0
# # while num>0:
# #     sum+=num%10
# #     num//=10
# # print(sum)

# num = int(input("enter a number :"))
# num1 = int(input("enter a number :"))
# print(num+num1)


# num = int(input("enter a number :"))
# if num >1:
#     for i in range(2,num):
#         if num %i==0:
#             print("not palindrom")
#             break
#         else:
#             print("prime number")


# n = int(input("enter termes :"))
# a= 0
# b = 1
# for i in range(n):
#     print(a)
#     a,b =b,a+b

# num = int(input("enter a number :"))
# rev = 0
# while num>0:
#     rev=rev*10+num%10
#     num//=10
# print(rev)

# num = int(input("enter a  number :"))
# fact = 1
# for i in range(1,num+1):
#     fact=fact*i
#     print(fact)

# num = int(input("enter a  number :"))
# for i in range(1,11):
#     print(num,'x','=', num*i)


#______________________________________________
# from exam import Bank

# SBI = Bank(535781180,"SBI0057","Sanika sumesh",4000)
# print(SBI.Bank_name)
# print(SBI._Balance)
#____________________________________________

# from exam import Bank
# SBI = Bank(535781180,"SBI0057","Sanika sumesh",4000)
# print(SBI.__account)


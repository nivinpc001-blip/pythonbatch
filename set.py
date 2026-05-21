# s = set()
# print(type(s))

# number = {1,2,3,4,'quset',5,6}
# print(number)

# for num in number:
#     print(num)

#length
# numbers = {1,2,3,4,"quset",5,6}
# print(numbers)
# for num in range(len(numbers)):
#     print(num)

# numbers = {1,2,3,4,"quset",5,6}
# for i,v in enumerate(numbers):             #index kittum position change avum karanam orderd alla
#     print(i,v)

# numbers = {'quest',1,2,(1,2,3),1.4,}
# print(numbers)

#opraters
# numbers = {1,2,3,4,"quset",5,6}
# numbers+={10}                                #error
# print(numbers)

# numbers = {1,2,3,4,"quset",5,6}
# print(numbers*2)                        #error



#add
# numbers = {1,2,3,4,"quset",5,6}
# numbers.add(10)
# print(numbers)                             #single element

# #update(multiple elements)
# numbers = {1,2,3,4,"quset",5,6}
# numbers.update([10,23,"nivin"])
# print(numbers)

#remove
# numbers = {1,2,3,4,"quset",5,6}
# numbers.remove(2)
# print(numbers)

# numbers = {1,2,3,4,"quset",5,6}
# numbers.remove(200)                #error
# print(numbers)



# #discard error
# numbers = {1,2,3,4,"quset",5,6}
# numbers.discard(3)                               #enth koduthalum error varul
# print(numbers)


#pop random elemnet remove cheyyan

# numbers = {1,2,3,4,"quset",5,6}
# numbers.pop()
# print(numbers)

#clear function
# numbers = {1,2,3,4,"quset",5,6}
# numbers.clear()
# print(numbers)

# #set opertors
# """union function """
# s1= {1,2,3,4,5}
# s2 = {4,5,6,7,8,9}
# result = s1.union(s2)
# # print(result)
# result =s1|s2     
# print(result)


#intersection  (comen value kittan)
# s1= {1,2,3,4,5}
# s2 = {4,5,6,7,8,9}
# # print(s1.intersection(s2))
# print(s1&s2)


#intersection update
# s1= {1,2,3,4,5}
# s2 = {4,5,6,7,8,9}
# s3 = { 5,6}
# s1.intersection_update(s2,s3)
# print(s1)
# print(s1&s2)

#diffrence 
# s1= {1,2,3,4,5}
# s2= {4,5,6,7,8,9}
# # print(s2.difference(s1))
# print(s1-s2)

#diifrence update function
# s1= {1,2,3,4,5}
# s2 = {4,5,6,7,8,9}
# s1.difference_update(s2)
# print(s1)


# #symmetric_diffrence
# s1= {1,2,3,4,5}
# s2 = {4,5,6,7,8,9}
# # result = s1.symmetric_difference(s2)
# result = s1^s2
# print(result)

# symmetric update
# s1= {1,2,3,4,5}
# s2 = {4,5,6,7,8,9}
# s1.symmetric_difference_update(s2)
# print(s1)


#is dissjoint methed
# s1= {1,2,3,4,5}
# s2 = {4,5,6,7,8,9}              #commen ayit illenkil true undenlil false
# print(s1.isdisjoint(s2))




#______________________________________________________




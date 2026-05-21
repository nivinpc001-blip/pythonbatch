# name = input("enter any name:")
# print(name.strip())
# print(name.title())
# if name[0].upper=="a":
#     print("priority access")
# else:
#     print("starnderd access")
# # -------------------------
# # 2
# s = input("enter a passwod:")

# length = len(s)
# f_two = s[:2]
# stares = "*" *(length-2)
# hidden = f_two + stares
# print('hidden:',hidden)
# print("length:",length)

# -------------------------
# s=input("enter a word:")
# n=len(s)
# if n%2==0:
#     k=n//2
#     print(s[k-1:k+1])
# else:
    # print(s[n//2])

#___________________________
class Bank:
      Bank_name ="SBI"
      def __init__(self,account_number,IFSC_CODE,hodler_name,Balance):
          print("account created....")
          self.__account=account_number
          self.IFSc=IFSC_CODE
          self.holder=hodler_name
          self._Balance = Balance
      def get_deatils(self):
          print(f"...........{Bank.Bank_name}..............\nACCOUNT NUMBER :{self.__account}\nIFSC CODE :{self.IFSc}\n Holder name :{self.holder}  Balance :{self._Balance}")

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


Sanika = Bank(4535781180,"SBI0057","Sanika sumesh",4000)
Sanika.get_deatils()
Sanika.get__Balance
Sanika.deposite(100)
Sanika.deposite(500)
Sanika.withdraw(100)
print(getattr(Sanika,'_Balance'))
print(hasattr(Sanika,'IFSC'))
setattr(Sanika,"balance",50000)
delattr(Sanika,"balance")

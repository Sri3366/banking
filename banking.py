class account:

    def __init__(self,name,balance):
        self.name=name
        self. __balance=balance

    def deposit(self,amount):
        self.__balance+=amount
        print(f"Amount after depositing:{self.__balance}")
    
    def withdrawl(self,amount):
        self.__balance-=amount
        print(f"Amount after withdrawl:{self.__balance}")
    
    def checkbalance(self):
        print(f"Nuv thagaletteka migilndhi {self.__balance}")
 
customer1=account("kiran",5000)
print(customer1.name)
#print(customer1.__balance) #This gives error because __balnce is a private variable
#To access private variable a function(checkbalance) is created

customer1.deposit(2000)
customer1.withdrawl(69)
customer1.checkbalance()

        

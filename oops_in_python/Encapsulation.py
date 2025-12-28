class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance #protected variable

    def get_balance(self):  ## getter
        return self.__balance
    
    def set_balance(self,newbalance): ## setter 
        self.__balance=newbalance

  
Acc1 = BankAccount("ishu sharma",100_00)
print(Acc1.get_balance())
Acc1.set_balance(200_00)
print(Acc1.get_balance())

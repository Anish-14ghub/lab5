class BankAccount:
    def __init__(self,account_holder,account_number,balance):
        self.name=account_holder
        self.acc_no=account_number
        self.bal=balance
    def deposit(self,amount):
        self.bal+=amount
        print(f"{amount} deposited sucessfully...")
        print(f"Current Balance = {self.bal}")
    def withdraw(self,amount):
        self.bal-=amount
        print(f"{amount} withdrwan sucessfully...")
        print(f"Current Balance = {self.bal}")
    def get_bal(self):
        print(f"Current Balance={self.bal}")
acc1=BankAccount("Anish",98765,129999)
acc1.deposit(10000)
acc1.withdraw(5000)
acc1.get_bal()

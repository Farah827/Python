class BankAccount:
    def __init__(self,int_rate=0.01 , balance =0):
        self.int_rate = int_rate
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount
        return self

    def withdraw(self,amount):
        if self.balance < amount:
            print("Insufficient funds: Charging a $5 fee")
            self.balance -= 5
            
        else:   
            self.balance -= amount
        return self
    
    def display_account_info(self):
        print(f"balance: {self.balance}") 
        return self

    def yield_interest(self):  
        if self.balance > 0:
            self.balance += self.balance * self.int_rate
        return self



account1 = BankAccount(0.02 ,1000 )
account2 = BankAccount(int_rate=0.03, balance=200)

account1.deposit(100).deposit(50).deposit(50).withdraw(2000).yield_interest().display_account_info()
account2.deposit(20).deposit(30).withdraw(50).withdraw(30).withdraw(100).withdraw(50).yield_interest().display_account_info()


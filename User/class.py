class User:
    def __init__(self,name ,balance=0):
        self.name=name
        self.balance= balance

    def make_withdrawal(self,amount):
        if amount > self.balance:
            print(f"{self.name} doesn't have enough balance to withdraw ${amount}.")
        else:
            self.balance -= amount   
        return self       

    def make_deposit(self ,amount):
        self.balance +=amount

    def display_user_balance(self):
        print(f"User:{self.name} , Balance:${self.balance}")

    def transfer_money(self,user,amount):
        if amount > self.balance:
            print(f"{self.name} doesn't have enough balance to transfer ${amount}.")
        else:
            self.balance -= amount
            user.balance += amount
            print(f"{amount}$ trnsfered from {self.name} to {user.name}")
            print(f"sender user balance {self.balance} \n reciver user balance {user.balance}")
        return self    

    
    
u1 = User("farah")
u2 = User("u2")
u3 = User("u3")

u1.make_deposit(2000)
u1.make_deposit(50)
u1.make_deposit(66)
u1.make_withdrawal(50)
u1.display_user_balance()

u2.make_deposit(40)
u2.make_deposit(400)
u2.make_withdrawal(100)
u2.make_withdrawal(320)
u2.display_user_balance()

u3.make_deposit(1000)
u3.make_withdrawal(410)
u3.make_withdrawal(98)
u3.make_withdrawal(80)
u3.display_user_balance()

u1.transfer_money(u3,1000)


        
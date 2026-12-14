#ATM 

class Atm:
    #constructor
    def __init__(self):
        self.pin=''
        self.__balance=0
        # self.menu()
        
        
    def get_balance(self):
        return self.__balance
    
    
    def set_balance(self,new_value):
        if type(new_value)==int:
            
            
            self.__balance=new_value
            
        else:
            print('really ni**a?')
    # def menu(self):
    #     user_input=input(
    #         """
    #         Hi how can i help you?
    #         1.Press 1 to create pin
    #         2.Press 2 to change pin
    #         3.Press 3 to check balance
    #         4.Press 4 to withdraw
    #         5.Anything to exit
    #         """   
    #     )
    #     if user_input=='1':
    #         #create pin
    #         self.create_pin()
    #     elif user_input=='2':
    #         #change pin
    #         self.change_pin()
            
    #     elif user_input=='3':
    #         self.check_balance()
    #         #check balance
    #     elif user_input=='4':
    #         self.withdraw()
    #         #withdraw
    #     else:
    #         exit()
            
    def create_pin(self):
        user_pin=input('enter your pin')
        self.pin=user_pin
        user_balance=int(input('enter balance'))
        self.balance=user_balance
        print("pin created successfully")
        self.menu()
        
    def change_pin(self):
        old_pin=input("enter old pin")
        if old_pin==self.pin:
            new_pin=input("enter the new pin")
            self.pin=new_pin
            print("pin changed successfully")
            self.menu()
            #
        else:
            print("cant change the pin")
            
    def check_balance(self):
        user_pin=input("enter the pin")
        if(user_pin==self.pin):
            print("your balance is: ",self.balance)
            self.menu()
        else:
            print("incorrect pin!")
            self.menu()
            
            
    def withdraw(self):
        user_pin=input("enter the pin")
        if user_pin==self.pin:
            #allow
            amt=int(input("enter the amount"))
            if amt<=self.balance:
                self.balance-=amt
                print("withdrawl successfull balance is",self.balance)
                self.menu()
            else:
                print("not enough money")
        else:
            print("incorrect pin!!")
        self.menu()
            
    












    
obj =Atm()
obj.set_balance('ghd')
# print(obj.get_balance())

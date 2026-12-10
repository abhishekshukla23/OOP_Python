#ATM 

class Atm:
    #constructor
    def __init__(self):
        self.pin=''
        self.balance=0
        self.menu()
        
    def menu(self):
        user_input=input(
            """
            Hi how can i help you?
            1.Press 1 to create pin
            2.Press 2 to change pin
            3.Press 3 to check balance
            4.Press 4 to withdraw
            5.Anything to exit
            """   
        )
        if user_input=='1':
            #create pin
            self.create_pin()
        elif user_input=='2':
            #change pin
            self.change_pin()
            pass
        elif user_input=='3':
            pass
            #check balance
        elif user_input=='4':
            pass
            #withdraw
        else:
            exit()
            
    def create_pin(self):
        user_pin=input('enter your pin')
        self.pin=user_pin
        user_balance=input('enter balance')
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
    












    
obj =Atm()

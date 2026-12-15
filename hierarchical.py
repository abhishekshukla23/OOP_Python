class Phone:
    def __init__(self,price,brand,camera):
        print("Inside phone constructor")
        self.__price=price
        self.brand=brand
        self.camera=camera
        
    def buy(self):
        print("Buying a phone")
        
        
class SmartPhone(Phone):
    def __init__(self,ram,os,price,brand,camera):
        print("inside the child constructor")
        self.ram=ram
        self.os=os
        super().__init__(price,brand,camera)
        print("Buying a smartphone")
        super().buy()
        
class Tablet(Phone):
    def __init__(self):
        print("inside the tablet class")
        
    
    
s=SmartPhone(6,"ios",400000,"Apple",13)
s.buy()
t=Tablet()
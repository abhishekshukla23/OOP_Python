class Product:
  def buy(self):
    print("Product buy method")
    


class Phone:
    def __init__(self,price,brand,camera):
        print("Inside phone constructor")
        self.__price=price
        self.brand=brand
        self.camera=camera
        
    def buy(self):
        print("phone buy method")
        
##MRO -- Method resolution order
class SmartPhone(Product,Phone):
    def __init__(self,ram,os,price,brand,camera):
        print("inside the child constructor")
        self.ram=ram
        self.os=os
        super().buy()
    
    
s=SmartPhone(6,"ios",400000,"Apple",13)
s.buy()

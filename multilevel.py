class Product:
  def review(self):
    print("Product customer review")
    


class Phone(Product):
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
    
    
s=SmartPhone(6,"ios",400000,"Apple",13)
s.buy()
s.review()
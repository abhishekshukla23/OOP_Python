class Phone:
    def __init__(self,price,brand,camera):
        print("Inside phone constructor")
        self.price=price
        self.brand=brand
        self.camera=camera
        
    def buy(self):
        print("Buying a phone")
        
class SmartPhone(Phone):
    # def __init__(self, os,ram):
    #     self.os=os
    #     self.ram=ram
    #     print("Inside the SmartPhone constructor")
    
      def check(self):
          print(self.__price) 
         
        
        


s=SmartPhone("Android",2)


    
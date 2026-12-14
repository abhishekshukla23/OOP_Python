class Customer:
    
    def __init__(self,name,gender,address):
        self.name=name
        self.gender=gender
        self.address=address
        
    def print_address(self):
        print(self.address.get_city(),self.address.get_pin(),self.address.get_state())
        
    def edit_profile(self,new_name,new_city,new_pin,new_state):
        self.name=new_name
        self.address.set_city(new_city)
        self.address.set_pin(new_pin)
        self.address.set_state(new_state)
        
        
        
    

class Address:
    def __init__(self,city,pin,state):
        self.__city=city
        self.__pin=pin
        self.__state=state
    def get_city(self):
        return self.__city
    
    def set_city(self,new_city):
        self.__city=new_city
    
    def get_pin(self):
        return self.__pin
     
    def set_pin(self,new_pin):
        self.__pin=new_pin
    
    def get_state(self):
        return self.__state
    
    def set_state(self,new_state):
        self.__state=new_state
        
        

add1=Address('lucknow',225205,'up')
cust=Customer('abhishek','male',add1)
cust.print_address()

cust.edit_profile('harsh','noida',343434,'Uttar Pradesh')

cust.print_address()







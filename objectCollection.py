class Person:
    
    
    def __init__(self,name,gender):
        self.name=name
        self.gender=gender
        
p1=Person('abhishek','male')
p2=Person('saini','male')
p3=Person('Harsh','male')

L=[p1,p2,p3]

for i in L:
    print(i)
    
    
    
d={'p1':p1,'p2':p2,'p3':p3}

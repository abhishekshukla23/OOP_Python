class Person:
    
    def __init__(self,name,gender):
        self.name=name
        self.gender=gender
        
    
def greet(person):
    print('Hi my name is',person.name,'and I am a',person.gender)
    p1=Person('harsh','male')
    return p1
    

p=Person('Abhishek','male')
ans=greet(p)
print(ans.name)
print(ans.gender)
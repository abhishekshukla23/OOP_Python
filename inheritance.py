class User:
    
    def __init__(self):
        self.name='nitish'
    
    def login(self):
        print('login')
        
##child class
class Student(User):
    
    # def __init__(self):
    #     self.roll=
        
    #     rollno=100 
        
    def enroll(self):
        print('enroll into the course')
        
    
    
    
u=User()

s=Student()

print(s.name)
# print(s.rollno)
s.login()
s.enroll()
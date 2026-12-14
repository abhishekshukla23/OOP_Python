class Point:
    
    def __init__(self,x,y):
        self.x_cod=x
        self.y_cod=y
        
    def __str__(self):
        return '<{},{}>'.format(self.x_cod,self.y_cod)
       
    def euclidean_distance(self,other):
        return ((self.x_cod-other.x_cod)**2+(self.y_cod+other.y_cod)**2)**0.5
    
    def distance_from_origin(self):
        return self.euclidean_distance(Point(0,0))


# p1=Point(1,6)
# p2=Point(4,7)
# print(
# p1.euclidean_distance(p2))

# print(p1.distance_from_origin())



class Line:
    def __init__(self,A,B,C):
        self.A=A
        self.B=B
        self.C=C
    
    
    def __str__(self):
        return '{}x+{}y+{}={}'.format(self.A,self.B,self.C,0)
    
    def point_on_line(line,point):
        if line.A*point.x_cod+line.B*point.y_cod+line.C==0:
            return "lies on the line"
        else:
            return "doesnot lie on the line"
        
    def shortest_distance(line,point):
        return abs(line.A*point.x_cod+line.B*point.y_cod+line.C)/(line.A**2+line.B**2)
    
    def intersect(self,other):
        if self.A*other.B-other.A*self.B==0:
            return True
        else:
            return False
        
        

l1=Line(3,4,0)
p1=Point(0,0)
l2=Line(3,4,0)
 
 
# print(l1.point_on_line(p1)
# )

# print(l1.shortest_distance(p1))

print(l1.intersect(l2))
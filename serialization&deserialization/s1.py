#serialization using json


import json
#list
# L=[1,2,3,4]

# with open('demo.json','w') as f:
#     json.dump(L,f)
    
    
    
    
    #dict
# d={
#     'name':'abhishek',
#     'gender':'male'
# }
# with open('demo.json','w') as f:
#     json.dump(d,f)
    

# with open('demo.json','r') as f:
#     d=json.load(f)
#     print(d)
#     print(type(d))
    

##tuple
# t=(1,2,3,4)
# with open('demo.json','w') as f:
#     json.dump(t,f)
    


with open('demo.json','r') as f:
    d=json.load(f)
    print(d)
    print(type(d))
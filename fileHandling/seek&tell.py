# with open('sample.txt','r') as f:
#     print(f.read(10))
#     print(f.tell())
#     f.seek(0)
#     print(f.read(10))


##working with binary files

# with open('rock.png','r') as f:
#     f.read()  ##fails
    
    
with open('rock.png','rb') as f:
    with open('copy.png','wb') as cp:
        cp.write(f.read())
        
    
    
    
    
# with open('sample.txt','r') as f:
#     print(f.read())


# with open('sample.txt','r') as f:
#     print(f.read(5)) ##first these
#     print(f.read(5))  ## these chars will be printed by next
    
    


# big_List=['Betelgeuse\n' for i in range(1000)]
    
    
# with open('big.txt','w') as f:
#     f.writelines(big_List)  


##loading big files in chunks using buffer

with open('big.txt','r') as f:
    chunk_size=100
     
    while(len(f.read(chunk_size))):
        print(f.read(chunk_size),end='')
        f.read(chunk_size)
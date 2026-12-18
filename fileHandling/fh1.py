#writing into file

# f=open('sample.txt','w')
# f.write('hello world')
# f.close()

##writing multiple string


# f=open('sample.txt','w')
# f.write('hello world')
# f.write('\nhow are you')
# f.close()


##file already present


# f=open('sample.txt','a')
# f.write('\nabhishek')
# f.close()



#write lines
# L=['hello\n','hi\n','how are you\n','fine..\n']

# f=open('sample.txt','w')
# f.writelines(L)
# f.close()


 
 ##read
 
# f=open('sample.txt','r')
# temp=f.read()
# print(temp)
# f.close()


##reading upto chars

# f=open('sample.txt','r')
# temp=f.read(2)
# print(temp)
# f.close()


##readline() -> to read line by line

# f=open('sample.txt','r')
# print(f.readline(),end='')
# print(f.readline(),end='')
# f.close()


# reading entire line using readline
f=open('sample.txt','r')
while f.readline()!='':
    print(f.readline(),end='')
f.close()


# write mode---->
# f=open("myfile.txt","w") 
# read mode---->
# f=open("myfile.txt","r")
# append mode---->
# f=open("myfile.txt","a")
# binarymode---->
# f=open("myfile.txt","rb")
# text=f.read()
# print(text)
# f.write("hello, my friend how are you?")
# f.close()
with open('myfile.txt','a') as f:
    f.write("\nhello my friend i'm inside myfile")

# def fun(a,b,c=4):
#     print(a+b+c)
# fun(4,6)  #default argument

# def fun(*numbers): #passing tuples
#     print(type(numbers))
#     sum=0
#     for i in numbers:
#         sum=sum+i
#     print("Average of number=", sum/len(numbers))
# fun(10,20,30,40) # tuple

# def names(**name): #passing dicitonary
#     print(type(name))
#     print("hello !!",name["fname"],name["Mname"],name["lname"])
# names(fname="rohit",Mname="pratap",lname="yaduvanshi")
i=0
while(i<=5):
    print(i)
    i=i-1
    if(i%100==0):
      break  
        

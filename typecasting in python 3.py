#explisit typecasting
a="234"
b="456"
#print sum of a and b--->
a=int(a)
b=int(b)
print(a+b)
print(type(a))
print(type(b))
print(int(a)+int(b))
#implicit typecasting
c=1.9 #----> float
d=9   #----> int (python automatically change into float)
print(c+d) #----> float + float---> float(implicit typecasting)

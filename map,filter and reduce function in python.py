l=[1,2,3,4,5,6]
newl=[]
def cube(x):
    return x*x*x
for item in l:
    newl.append(cube(item))
print(newl)

#MAP function-->
newll=list(map(cube,l))
print(newll)

#filter function--->
l2=[2,4,5,2,3,2,7,2,6,3,2,5,5,2,7]
n=list(filter(lambda x:x>4,l2))
print(n)

def cube(c):
    return c*c*c
#reduce function-->
from functools import reduce
data=[32,34,55,76,87,64,46,44,32,56]
sum=reduce(lambda x,y: x+y,data)
sum2=list(map(cube,data))

print(sum)
print(sum2)

cube=lambda X: X*X*X
print(cube(5))

double=lambda x: x*x
print(double(6))

def fun(fu,value):
    return value+fu(value)
print(fun(cube,10))

average1=lambda x,y:(x+y)/2

average2=lambda x,y,z:(x+y+z)/3

print(average1(10,20))

print(average2(10,20,30))

fun1=lambda x,y,z:print(f"{x}*{y}*{z}={x*y*z}")
print(fun1(3,4,5))
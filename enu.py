marks=[12,56,32,98,13,45,1,5,4]
for index,mark in enumerate(marks):
    print(index+1,mark)



#factorial -program
def factorial(n):
    if n<0:
        return "value shuold be non-negative"
    elif n==0:
        return 0
    elif n==1:
        return 1
    return n*factorial(n-1)
print(factorial(8))


#fibonacci-program
def fibonacci(n):
    if n==0:
        return 0
    if n==1:
        return 0
    if n==2:
     return 1
    return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(6))
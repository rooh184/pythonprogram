def factorial(n):
    if n<0:
        return "factorial of -ve number not possible"
    fact=1
    for k in range(1,n+1):
        fact*=k
    return fact
a=int(input("enter any number:"))
print(factorial(a))
def factorial_iterative(n):
    if n<0:
        return "factorial is not defined for negative numbers"
    result=1
    for i in range(1,n+1):
        result*=i
    return result
print(factorial_iterative(5))


#Built in method to find factorial------>>>
import math
print(math.factorial(5))
def factorial(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    return n*factorial(n-1)
print(factorial(5))

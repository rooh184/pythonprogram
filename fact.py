def factorial(n):
    if n==0:
        return 1
    elif n==1:
     return 1
    else:
     return n*factorial(n-1)
    # fact=1
    # for i in range(1,n+1):
    #     fact=fact*i
    # return fact
print(factorial(0))
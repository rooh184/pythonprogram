# x=int(input("enter the value of x:"))
# match x:
#     case 0:
#         print("X is zero")
#     case _ if(x<0):
#         print("X is Negative number")
#     case _ if(x>0):
#         print("X is positive number")
#     case _ if(x==x):
#         print("X is Equal to itself")
#     case _:
#         print(x)

# Inputing Natural Number
number = int(input("Enter the Natural Number: "))
 
# j ranges from 1 to n
for j in range(1, number+1):
 
    # Initializing List
    a = []
 
    # i loop ranges from 1 to j
    for i in range(1, j+1):
        print(i, sep=" ", end=" ")
        if(i < j):
            print("+", sep=" ", end=" ")
        a.append(i)
    print("=", sum(a))
 
print()

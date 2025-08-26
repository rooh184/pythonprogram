# row=int(input("enter the number of row:"))
# col=int(input("enter the number of col:"))
matrix1=[[1,2,3],[4,5,6],[7,8,9]]
matrix2=[[2,5,6],[6,4,3],[5,8,9]]
matrix3=[[0,0,0],[0,0,0],[0,0,0]]
# for i in range(row):
#     for j in range(col):
#         matrix1.append(int(input("enter the element of matrix first:")))
print("element of matrix first is:")
for row in matrix1:
    for element in row:
        print(element,end=' ')
    print("")   
print("element of matrix second is:")
for row in matrix2:
    for element in row:
        print(element,end=' ')
    print("")   
for i in range(len(matrix1)):
    for j in range(len(matrix1[0])):
        matrix3[i][j]=matrix1[i][j]+matrix2[i][j]
print("addition of two matrix is:")
for row in matrix3:
    for element in row:
        print(element,end=' ')
    print()    



import numpy as np
a=np.array([[1,1,2],[2,2,3],[3,3,4]])
b=np.array([[4,4,5],[5,5,6],[6,6,7]])   
print("element of matrix first is:")
print(a)
print("element of matrix second is:")
print(b)     
print("addition of two matrix is:")
c=np.add(a,b)
print(c)
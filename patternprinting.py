# row=6
# for i in range(row):
#     for j in range(row-i-1):
#         print(" ",end="")
#     for j in range(2*i+1):
#         print("*",end="")
#     print()
# rows = 5
# for i in range(rows):
# for j in range(rows):
#     print("****",end="\n")
# print()
# rows = 5
# for i in range(rows, 0, -1):
#     for j in range(1, i + 1):
#         print("*", end=" ")
# #     print()
# rows=6
# for i in range(rows):
#     for j in range(rows-i-1):
#         print(" ",end="")
#     for j in range(2*i+1):
#         print("*",end="")
#     print()
rows=5
for i in range(0,rows):
    for j in range(2*i-1):
        print("*",end=" ")
    print()
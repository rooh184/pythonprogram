l=["rohit yadav",10.1,2005,"the dark side1 of the moon",("shiva","putul"),(23,45)]
print(l)
print(l[4][1])
print(l[5][1])
for it in l:
    print(it)
l1=["Rohit yadav","shivesh yadav","shweta yadav","ramesh prasad yadav","Indu devi"]
for i in l1:
    print(i)
    for k in i:
        print(k)
l3=l+l1
print(l3)
l3.extend(["shambhavi","saksham"])
print(l3)
l1.append(["shambhavi","saksham"])
print(l1)
print(len(l1))
l1[0]="ROHIT YADAV"
print(l1)
l4=l1[:] #clone of l1 store in l4
print(l4)
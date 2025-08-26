set1={"pop","rock","soul","R&B","disco"}
print(set1)
set1.add("Rohit Yadav")
print(set1)
set1.remove("R&B")
print(set1)
print("Rohit Yadav" in set1)
print("Rohit" in set1)
# ---------->>> Intersection in two sets---->>
set2={"pop","top","push","insert","delete"}
set3={"pop","top","push","insert"}
set4=set2&set3 #--> intersection in two sets
print(set4)
set5=set4.union(set2) #print(set4.union(set2))-->another way to print
print(set5)
print(set4.issubset(set2))
print(len(set2))
for i in set2:
    print(i)
    for k in i:
        print(k)

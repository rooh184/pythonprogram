d1={"rohit":2005,"saksham":2007,"shambhavi":2006,"shiva":2016,"shweta":2008}
print(d1)
print(len(d1))
print(d1["rohit"])
d1["mukesh"]=1997
print(d1)
for i in d1:
    print(i)
print("mukesh" in d1)
print(d1.keys())
print(d1.values())
del(d1["shambhavi"])
print(d1)
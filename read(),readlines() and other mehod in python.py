# f=open('myfile.txt','r')
# while True:
#     line=f.readlines()
#     print(line)
#     if not line:
#         print(line,type(line))
#         break 
f=open('marks.txt','r')
i=0
while True:
    i=i+1
    line=f.readline()
    if not line:
        break
    m1=int(line.split(",")[0])
    m2=int(line.split(",")[1])
    m3=int(line.split(",")[2])
    print(f"marks of student {i} in math is={m1}")
    print(f"marks of student {i} in phys is={m2}")
    print(f"marks of student {i} in chem is={m3}")
print(line)
   
fruits=['apple','banana','mango','graps']
for index,fruit in enumerate(fruits):
    print(index,fruit)


colors={'red':23,'yellow':34,'green':45,'white':67,'blue':78,'voilate':89,'black':105}
for index,color in enumerate(colors):
    print(dict[colors],index)
colors.popitem()
print(dict[colors])


marks=[65,56,67,46,54,71,70]
for index,mark in enumerate(marks):
    print(index+1,mark)
    if(index==5):
        print("this is marks of rohit and he is got the highest marks in the class")
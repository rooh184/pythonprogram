import random
def check(com,user):
    if(com==user):
        return 0
    elif(com==0 and user==1):
        return -1
    elif(com==1 and user==2):
        return -1
    elif(com==2 and user==0):
        return -1
    return 1
com=random.randint(0,2)
user=int(input("press 0 for snake  press 1 for water  press 2 for gun"))
score=check(com,user)
print('you:',user)
print('computer:',com)
if score==0:
    print("game draw")
if(score==-1):
    print("you lose")
else:
    print("you win")

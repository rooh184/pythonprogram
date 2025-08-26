import random
def check(comp,user):
    if(comp==user):
        return 0
    if(comp==0 and user==1):
        return -1
    if(comp==1 and user==2):
        return -1
    if(comp==2 and user==0):
        return -1
comp=random.randint(0,2)
user=int(input("enter 0 for snake 1 for water and 2 for gun:"))
# if(user>2):
#     print("invalid entry in the game")
score=check(comp,user)
print("you:",user)
print("computer:",comp)
if score==0:
    print("match tied")
if score==-1:
    print("you loss the game")
else:
    print("you win the match")
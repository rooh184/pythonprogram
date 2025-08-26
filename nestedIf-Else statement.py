num=int(input("enter any number you want:"))
if(num<0):
    print("the number you entered is negative")
elif(num>0):
    if(num>0 and num<10):
        print("the number you entered is between 1-9")
    elif(num>=10 and num<=20):
        print("the number you entered is between 10-20")
    else:
        print("the number you entered is greater than 20")
else:
    print("Nmber is zero")        
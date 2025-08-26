def func():
    try:
        list1=[1,2,3,4,5,6]
        i=int(input("enter the index:"))
        print(list1[i])
        return 1
    except:
        print("some error ocurred!!")
        return 0
    finally:
        print("I will always executed")
print(func())
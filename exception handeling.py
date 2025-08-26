a=(input("enter any integer:"))
print(f"table of {a} is:")
try:
    for i in range(1,11):
        print(f"{int(a)} X {i}=",int(a)*i)
# except Exception as e:
#     print(e)
# except ValueError:
except:
    print("Number entered is not integer")

# try:
#     num=int(input("enter an integer:"))
#     a=[12,34,56]
#     print(a[num])
# except ValueError:
#     print("Number entered is not an integer")
# except IndexError:
#     print("Index Error")
try:
    a=["Rohit",100,300,"sam"]
    # b=int(input("enter any integer:"))45
    for i in a:
        print(i)
except:
    print("sorry error occured!!")
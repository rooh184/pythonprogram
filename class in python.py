# class person:
#     name="rohit"
#     occ="student"
#     def info(self):
#         print(f"{self.name} is a {self.occ}")
# a=person()
# print(a.name,a.occ)
# a.info()
class evenodd:
    def __init__(self,n):
        self.n=n
    def checkevenodd(self):
        if self.n%2==0:
            print(f"{self.n} is even")
        else:
            print(f"{self.n} is odd")   
x=int(input("enter any number you want:"))
a=evenodd(x)
a.checkevenodd()
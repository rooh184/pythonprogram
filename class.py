class strudent:
    def __init__(self,name):
        self.name=name
    def show(self):
        print(self.name)
a=str(input("enter the name:"))
b=strudent(a)
b.show()


class employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def showdetial(self):
        print(f"the name of employee:{self.id} is {self.name}")
class language(employee):
    def showlanguage(self):
        print("the default language is python")
e1=employee("rohit yadav",2000)
e2=employee("shiva",3000)
e3=language("sam",4000)
e1.showdetial()
e2.showdetial()
e3.showdetial()
e3.showlanguage()
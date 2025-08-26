class Complexnumber:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def display(self):
        sign='+' if self.img>=0 else '-'
        print(f"{self.real} {sign} {abs(self.img)}i")
    def add(self,other):
        return Complexnumber(self.real + other.real,self.img+other.img)
    def subtract(self,other):
        return Complexnumber(self.real-other.real,self.img-other.img)
    
c1=Complexnumber(10,20)
c2=Complexnumber(40,30)
c1.display()
c2.display()
c1.add(c2).display()

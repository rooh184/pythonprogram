def greet(fx):
    def mfx(*arg,**kwargs):
        print("good morning")
        fx(*arg,**kwargs)
        print("Thanks for using this function")
    return mfx
@greet   #----> Decorator
def hello():
    print("hello world")
@greet   #----> Decorator
def add(a,b):
    print(a+b)
hello()
add(12,13)
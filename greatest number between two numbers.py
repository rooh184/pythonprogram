#----->>>GREATEST NUMBER BETWEEN TWO NUMBERS
num=int(input("enter value of num1:"))
num2=int(input("enter value of num2:"))
if(num>num2):
  print("first number is greatr than second number")
else:
  print("second number is greater than first number" )
 #---->> GREATEST NUMBER BETWEEN THREE NUMBERS------>>>
a=int(input("enter the value of a:"))
b=int(input("enter the value of b:"))
c=int(input("enter the value of c:"))
if(a>b and a>c):
  print("a is greatest")
elif(b>a and b>c):
  print("b is greatest")
else:
  print("c is greatest")  
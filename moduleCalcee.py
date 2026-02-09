choice=int(input("Enter your choice 1.Add 2.Sub 3.Mul 4.Div:"))
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
def Add(a,b):
    return a+b
def Sub(a,b):
    return a-b
def Mul(a,b):
    return a*b
def Div (a,b):
     return a/b
if choice ==1:
    res=Add(a,b)
elif choice ==2:
    res=Sub(a,b)
elif choice ==3:          
    res=Mul(a,b)
elif choice ==4:
    res=Div(a,b)
else:
    print("Invalid Choice")
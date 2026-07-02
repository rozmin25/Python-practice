def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def div(a,b):
    return a/b
def mul(a,b):
    return a*b
a=int(input("Enter a:"))
b=int(input("Enter b:"))
while True:
    print("----Operations----")
    print(" 1.Add \n 2.Subtract \n 3.Multiply \n 4.Divide \n 5.Square \n 6.Cube \n 7.Chnage Numbers \n 8.Exit")
    choice=int(input("Enter your choice:"))
    match choice:
        case 1:
            print(add(a,b))
        case 2:
            print(sub(a,b))
        case 3:
            print(mul(a,b))
        case 4:
            print(div(a,b))
        case 5:
            print("square of a:",a*a)
            print("square of b:",b*b)
        case 6:
            print("cube of a:",a*a*a)
            print("cube of b:",b*b*b)
        case 7:
            a=int(input("Enter new a:"))
            b=int(input("Enter new b:"))
        case 8:
            break
        case _:
            print("Invalid Choice")
    
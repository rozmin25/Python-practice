try:
    username=input("Enter username : ")
    password=int(input("Enter password : "))
    if username=="admin" and password==1234:
        print("Login successfully")
    else:
        print("Invalid username or password")
except ValueError:
    print("password must be number")

    
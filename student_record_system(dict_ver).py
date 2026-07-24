student={}
def add():
    found=False
    name=input("Enter name : ")
    for key in student:
        if name==key:
            print("Student already exist")
            found=True
            break
    if found==False:
        marks=int(input("Enter marks : "))
        student[name]=marks
def display():
    if len(student)==0:
        print("No student found.")
        return
    else:
        for key,value in student.items():
            print(key,"-",value)
def search():
    s=input("Enter student name : ")
    found=False
    for key,value in student.items():
        if s==key:
            print(key,"-",value)
            found=True
    if found==False:
            print("Student not found") 
def update():
    up=input("Enter name of student:")
    nm=int(input("Enter new marks : "))
    found=False
    for key,value in student.items():
        if up==key:
            student[key]=nm
            found=True
            print("Updated successfully")
            display()
    if found==False:
        print("Name not found")
def remove():
    found=False
    rem=input("Enter name of student:")
    for key,value in student.items():
        if rem==key:
            found=True
            student.pop(key)
            print("Removed Successfully")
            display()
            break
    if found==False:
        print("Student Not found")
while True:
    print(" 1.Add Student \n 2.Display Student \n 3.Search Student \n 4.Update student \n 5.Remove \n 6.Exit \n")
    choice=int(input("Choose option : "))
    match choice:
        case 1:
            add()
        case 2:
            display()
        case 3:
            search()
        case 4:
            update()
        case 5:
            remove()
        case 6:
            break
        case _:
            print("Invalid Choice")
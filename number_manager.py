num=[]
def add():
    n=int(input("Enter Number: "))
    num.append(n)
    print("Added Succesfully!")
def display():
    if len(num)==0:
        print("No numbers found.")
        return
    else:
        for n in num:
            print(n)
def search():
    found=False
    search=int(input("Enter number to serach: "))
    for i in range(len(num)):
        if search==num[i]:
            print(f"Found:{num[i]}")
            found=True
            break
    if found==False:
        print("Number not found")
def rem():
    found=False
    r=int(input("Enter number to remove:"))
    for i in range(len(num)):
        if r==num[i]:
            num.remove(r)
            found=True
            print("Succefully removed")
            break
    if found==False:
        print("Number not found")
    display()
print('''----NUMBER MANAGER----
      1.Add Number
      2.Display Number
      3.Search Number
      4.Remove Number
      5.Exit''')
while True:
    choice=int(input("What you want to do?: "))
    match choice:
        case 1:
            add()
        case 2:
            display()
        case 3:
            search()
        case 4:
            rem()
        case 5:
            break
        case _:
            print("Invalid Choice")
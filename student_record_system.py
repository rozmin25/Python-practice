names=[]
marks=[]
def add():
    name=input("Enter name : ")
    names.append(name)
    mark=int(input("Enter total marks : "))
    marks.append(mark)
def display():
    if len(names)==0:
        print("No students found.")
        return
    for i in range(len(names)):
        print(names[i],"-",marks[i])
def highest_marks():
    hn=names[0]
    hm=marks[0]
    for i in range(len(marks)):
        if marks[i]>hm:
            hm=marks[i]
            hn=names[i]
    return hn,hm
def lowest_marks():
    l=marks[0]
    ln=names[0]
    for i in range(len(marks)):
        if marks[i]<l:
            l=marks[i]
            ln=names[i]
    return ln,l
def average():
    total=0
    for i in range(len(marks)):
        total=total+marks[i]
    avg=total/len(marks)
    print("AVERAGE : ",avg)
def search():
    s=input("Enter name to search : ")
    for i in range(len(names)):
        if s==names[i]:
            print(names[i],"-",marks[i])
        
        
while True:
    print("1.Add Student \n 2.Display Student \n 3.Highest Marks \n 4.Lowest Marks \n 5.Average \n 6.Search Student \n 7.Exit \n")
    choice=int(input("Choose option : "))
    match choice:
        case 1:
            add()
        case 2:
            display()
        case 3:
            name,mark=highest_marks()
            print("Highest value :",name,"-",mark)
        case 4:
            name,mark=lowest_marks()
            print("lowest value :",name,"-",mark)
        case 5:
            average()
        case 6:
            search()
        case 7:
            break
        case _:
            print("Invalid Choice")
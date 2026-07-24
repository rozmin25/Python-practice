def write_diary():
    file=open("diary.txt","a")
    text=input("Write today's Diary :\n")
    file.write("\n----------------------\n")
    file.write(text)
    file.close()
def read_diary():
    file=open("diary.txt","r")
    for line in file:
        print(line.strip())
    file.close()
while True:
    print("-------------MY DIARY-------------")
    print("1.Write diary \n2.Read Diary \n3.Exit")
    choice=int(input("Enter your choice:"))
    match(choice):
        case 1:
            write_diary()
        case 2:
            read_diary()
        case 3: 
            break
        case _:
            print("Invalid choice")
import random as rd
while True:
    print("-----MENU-----")
    print("""
    1.Generator Lucky Number
    2.Roll Dice
    3.Exit""")
    choice=int(input("Enter your choice:"))
    match choice:
        case 1:
            print("Lucky number : ",rd.randint(1,100))
        case 2:
            print("Dice number : ",rd.randint(1,6))
        case 3:
            break
        case _:
            print("Invalid choice")
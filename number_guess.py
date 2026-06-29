secret=8
guess=int(input("Guess the number : "))
while guess != secret:
    print("Wrong guess")
    guess=int(input("Guess again : "))
print("Correct!")
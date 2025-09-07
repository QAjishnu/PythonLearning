a = int(input("Enter your lucky number"))
match a:
    case 1:
        print("you won camera")
    case 3: 
        print("you won $3")
    case 6:
        print("you won a foreign trip")
    case _:
        print("Better luck next time")
        
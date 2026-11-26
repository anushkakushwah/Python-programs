num = int(input("Enter any num between 1 to 10 : "))

match num:
    case 1:
        print("One")

    case 2:
        print("Two")

    case 3:
        print("Three")

    case _:
        print("Default case ")
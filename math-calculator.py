print("The below are options to perform:")
print("1.addition")
print("2.division")
print("3.absolute value")
print("4.power")
print("5.round off")
print("6.number character")
print("7.ascii value")
print("8.character number")
choice=int(input("enter the choice(1-8):"))
match choice:
    case 1:
        x=int(input("enter num1:"))
        y=int(input("enter num2:"))
        print("addition:",sum((x,y)))
    case 2:
        x=int(input("enter num1:"))
        y=int(input("enter num2:"))
        print("division:",divmod(x,y))
    case 3:
        x=int(input("enter num1:"))
        print("absolute value:",abs(x))
    case 4:
        x=int(input("enter num1:"))
        y=int(input("enter num2:"))
        print("power value:",pow(x,y))
    case 5:
        x=int(input("enter num1:"))
        print("roundoff value:",round(x))
    case 6:
        x=int(input("enter num:"))
        print("character of the number:",chr(x))
    case 7:
        x=input("enter character:")
        print("Ascii value of the number:",ascii(x))
    case 8:
        x=input("enter a character:")
        print("Number of the given character is:",ord(x))
    case _:
        print("invalid choice")








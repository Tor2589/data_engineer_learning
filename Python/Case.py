day = 7
match day:
    case 1 :
        print("Weekday")
    case 2 :
        print("Weekday")
    case 3 :
        print("Weekday")
    case 4 :
        print("Weekday")
    case 5 :
        print("Weekday")
    case 6 :
        print("Weekend")
    case 7 :
        print("Weekend")
    case _ :
        print("Invalid Input")

day = 41
match day:
    case 1|2|3|4|5 :
        print("Weekday")
    case 6|7 :
        print("Weekend")
    case _ :
        print("Invalid Input")



day_in = input('Enter working day of the week (3 letters only)')
day = day_in.lower()

match day:
    case 'mon':
        print("Monday")
    case 'tue':
        print("Tuesday")
    case 'wed':
        print("Wednesday")
    case 'thu':
        print("Thursday")
    case 'fri':
        print("Friday")
    case _:
        print("Wrong day entered")




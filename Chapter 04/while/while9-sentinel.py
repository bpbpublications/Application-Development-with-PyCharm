day = -1
week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
while day != 0:
    day_in = input('Enter 1-7 to get day of the week (0 for exit)')
    day = int(day_in)
    if 1 <= day <= 7:
        print(week[day-1])
    elif day == 0:
        print("Exiting")
    else:
        print("Wrong day entered")





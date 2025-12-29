while(True):

    hour = int(input("Enter time in HOURS: "))
    period = input("Enter (AM/PM): ").strip().upper()

    if period == "AM":
        if hour == 12:
            hour_24  = 0
        else:
            hour_24 = hour

    elif period == "PM":
        if hour == 12:
            hour_24 = 24
        else:
            hour_24 = hour + 12
    else:
        print("Invalid Data")

    if 0 <= hour_24 < 12:
        print("manchi podduna")
    elif hour_24 >=12 and hour_24 < 16 :
        if hour_24 == 12:
            print("Poi Tinu Po")
        print("Good Afternoon")
    elif hour_24 >= 16 and hour_24 <=  20 :
        print("Good evening, vaddu le po ra rey")
    else:
        print("Em undile paduko inka")








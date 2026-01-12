def ft_water_reminder():

    lastday = int(input("Days since last watering: "))

    if lastday > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")

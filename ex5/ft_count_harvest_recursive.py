def ft_count_harvest_recursive():

    days = int(input("Days until harvest: "))

    def recurse(current, limit):

        if current > limit:
            print("Harvest time!")
            return
        print(f"Day {current}")
        recurse(current + 1, limit)

    recurse(1, days)

def main():
    input_time = input("What time is it? ")
    input_time = convert(input_time)

    if 7.0 <= input_time <= 8.0 :
        print("Breakfast time")
    elif 12.0 <= input_time <= 13.0:
        print("Lunch time")
    elif 18.0 <= input_time <= 19.0:
        print("Dinner time")
    else:
        pass

def convert(time):
    time = time.split(":")
    hours, minutes = time
    hours = float(hours) * 60
    minutes = float(minutes)
    time = (hours + minutes) / 60
    return time


main()
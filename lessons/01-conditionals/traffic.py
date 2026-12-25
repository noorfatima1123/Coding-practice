color=str(input("Enter a traffic light color: ")).lower()
if not color.isalpha():
    print("Enter color only!")
match color:
    case "red":
        print("Stop")
    case "yellow":
        print("Get Ready!")
    case "green":
        print('Go')
    case _:
        print("Please enter a valid color")




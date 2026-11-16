#5 mins
#Ask the user what day of the week it is.
#  If they type "Friday", print Almost the weekend!; otherwise, print Keep working hard!.

week=str(input("What's the day today? ")).lower()
if not week.isalpha():
    print("Please enter a day only!")
else:
    match week:
        case "friday":
            print("Almost the weekend!")
        case _:
            print("Keep working hard!")
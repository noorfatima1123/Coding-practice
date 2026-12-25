"""Ask for a number of hours. Print how many full days and how many leftover hours, 
e.g. 50 → 2 days 2 hours.
"""
def main():
    hours=int(input("Enter the number hours: "))
    full_days=days(hours)
    rem_hours=leftover_hours(hours)
    print(f"The total number of days are {full_days}")
    print(f"The total number of remaining hours are {rem_hours}")

def days(hours):
    full_days= int(hours/24)
    return full_days

def leftover_hours(hours):
    rem_hours=hours%24
    return rem_hours
main()
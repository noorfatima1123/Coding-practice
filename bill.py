"""Ask for the total bill, the number of people, and the tip percentage. 
Print how much each person pays, formatted with 2 decimals.
"""
def main():
    bill=float(input("What's the total bill? "))
    people=int(input("What's the number of people? "))
    tip_percent=float(input("What's the tip percentage? (in decimal) "))

    payment = pay(bill, tip_percent, people)
    print(f"The total payment each person pays is {payment:.2f}")

def pay(bill, tip_percent, people):
    payment=(bill + tip_percent)/people
    return payment
main()
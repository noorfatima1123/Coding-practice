
def calculate_change(amount_due, amount_paid):
    quarter = 0
    dime = 0
    nickel = 0
    pennies = 0
    total_coins = 0

    if amount_paid < amount_due:
        print("Insufficient payment!")
        return None

    else:
        change = amount_paid - amount_due

        while change >= 25:
            change -= 25
            quarter += 1
            total_coins += 1

        while change >= 10:
            change -= 10
            dime += 1
            total_coins += 1

        while change >= 5:
            change -= 5
            nickel += 1
            total_coins += 1

        while change >= 1:
            change -= 1
            pennies += 1
            total_coins += 1

    print(f"Quarters: {quarter}")
    print(f"Dimes: {dime}")
    print(f"Nickels: {nickel}")
    print(f"Pennies: {pennies}")
    print(f"Total coins dispensed: {total_coins}")

    return total_coins


amount_due = 890
amount_paid = int(input("Enter the amount paid: "))

result = calculate_change(amount_due, amount_paid)
print("Returned value:", result)

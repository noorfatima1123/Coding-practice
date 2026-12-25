#Ask for principal, rate (% per year), and years. Print the interest earned and the total amount.
def main():
    principal=float(input("What is the principal amount? "))
    rate=float(input("What is the rate per year? "))
    years=int(input("What are the number of years? "))
    interest=interest_earned(principal, rate, years)
    amount=total_amount(principal, interest)
    print(f"The total interest is {interest}")
    print(f"The total amount is {amount}")

def interest_earned(principal, rate, years):
    interest=principal * rate * years / 100
    return interest
def total_amount(principal, interest):
    amount=principal + interest
    return amount
main()
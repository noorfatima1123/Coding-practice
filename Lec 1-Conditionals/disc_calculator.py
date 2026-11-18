#Ask the user for their total purchase amount. If the amount is over $100 **and** they are a 
# member (ask them "Are you a member? yes/no"), apply a 20% discount. 
# If they are over $100 but not a member, apply a 10% discount. Otherwise, no discount. 
# Print the final price.
#11 min
def discount(total_amount, n):
    return total_amount-((n/100)*total_amount)
def main():
    total_amount=float(input("Enter total purchase_amount: "))
    member=input("Are you a member? ")


    if total_amount>100:
        match member:
            case "y":
                n=20
                print(f"Your discounted price is {discount(total_amount, n)}")
    if total_amount>100:
        match member:
            case "n":
                n=10
                print(f"Your discounted price is {discount(total_amount, n)}")
    
main()

            

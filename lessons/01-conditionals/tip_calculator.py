"""
Write a program that prompts the user for a restaurant bill amount (as a float), 
calculates a 15% tip, and prints the tip amount and the final total, 
both formatted to 2 decimal places.
"""
def main():
    bill=float(input("What is the restaurant bill? "))
    
    tip=calculate_tip(to= int(15))
    res_bill=total_bill(tip, bill)
    print(f"The amount of tip is {tip:.2f}")
    print(f"The total bill is {res_bill:.2f}")

def calculate_tip(to= int(15)):
    tip=15/100
    return tip

def total_bill(tip, bill):
    res_bill= tip+bill
    return res_bill
main()
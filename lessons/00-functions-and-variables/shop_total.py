""""
Ask for the price of one item and the quantity bought. 
Add 5% tax. Print the subtotal, the tax amount, and the final total, each on its own line.
"""
def main():
    price=float(input("What is the price? "))
    quantity=int(input("What is the total quantity? "))

    total=subtotal(price, quantity)
    tax_amount=tax(total)
    final_total=full_total(total, tax_amount)

    print(f"The subtotal is {total}")
    print(f"The total tax is {tax_amount}")
    print(f"The final total is {final_total}")
def subtotal(price, quantity):
    total=(price*quantity)
    return total
def tax(total):
    tax_amount=(5/100)*total
    return tax_amount
def full_total(total, tax_amount):
    final_total=total+ tax_amount
    return final_total
main()




def main():   
    price = float(input("Enter the price of one item: "))
    if price>1000:
        discount_one=discount1(price)
        print(f"You have been offered a 10% discount. Your new price is: {discount_one}")
    elif price>=500:
        discount_two=discount2(price)
        print(f"You have been offered a 5% discount. Your new price is: {discount_two}")
    else:
        print(price)
    discount2(price)
def discount1(price):
    discount_one=price-((10/100)*price)
    return discount_one
def discount2(price):
    discount_two=price-((5/100)*price)
    return discount_two
main()

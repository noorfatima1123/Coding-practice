def main():   
    price = float(input("Enter the price of one item: "))
    if price>1000:
        n=10
        disc=discount(price,n)
        print(f"You have been offered a {n}% discount. Your new price is: {disc}")
    elif price>=500:
        n=5
        disc=discount(price,n)
        print(f"You have been offered a {n}% discount. Your new price is: {disc}")
    else:
        print(price)
    discount(price)
def discount(price,n):
    disc=price-((n/100)*price)
    return disc

main()
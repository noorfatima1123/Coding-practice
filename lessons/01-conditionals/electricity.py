def main():
    units = int(input("Enter the number of units: "))
    if units<100:
        n=10
        price= bill(units,n)
        print(f"Your bill is {price}")
    elif units>100:
        n=15
        price= bill(units,n)
        print(f"Your bill is: {price}")
    else:
        n=20
        price(units,n)
        print(f"Your bill is: {price}")
    bill(units,n)
def bill(units,n):
    price=(units*n)
    return price

main()

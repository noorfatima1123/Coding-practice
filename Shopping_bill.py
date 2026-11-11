def main():
    notebookPrice = float(input("Enter the price of a notebook: "))
    No_notebooks = float(input("Enter the number of notebooks purchased: "))
    penPrice = float(input("Enter the price of a pen: "))
    No_pen= float(input("Enter the number of pens purchased: "))
    total = total_cost(notebookPrice, No_notebooks, penPrice, No_pen)
    print(f"The total cost of the shopping bill is: {total}")
def total_cost(notebookPrice, No_notebooks, penPrice, No_pen):
    total = (notebookPrice * No_notebooks) + (penPrice * No_pen)
    return total
main()
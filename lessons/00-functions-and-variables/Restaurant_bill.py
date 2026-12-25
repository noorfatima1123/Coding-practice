def main():
    bill= float(input("What's the total restaurant bill?"))
    people= int(input("What's the total number of people?"))
    percent= float(input("What's the percentage of tip?"))
    total_tip = tip(bill,percent)
    total_bill= res_bill(bill, total_tip) 
    total_amount= amount(total_bill,people)
    print(f"The total tip is {total_tip:.2f}")
    print(f"The total bill is {total_bill:.2f}")
    print(f"The total amount per person is {total_amount:.2f}")
def tip(bill,percent):
    total_tip= (bill*percent)/100
    return total_tip
def res_bill(bill, total_tip):
    total_bill= bill + total_tip
    return total_bill
def amount(total_bill,people):
    total_amount= total_bill/people
    return total_amount
main()

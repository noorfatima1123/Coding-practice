def main():
    salary=float(input("What is your monthly salary?"))
    rent=float(input("What is your monthly rent?"))
    grocery=float(input("What is your grocery expense?"))
    transportation=float(input("What is your transportation expense?"))
    other=float(input("What are your other expenses?"))

    total_expense= expense(salary, rent, grocery, transportation, other)
    balance= remaining_balance(salary, total_expense)
    salary_per_year= annual_salary(salary)
    savings= annual_savings(balance)

    print(f"The total monthly expense is {total_expense}")
    print(f"The remaining balance is {balance}")
    print(f"The total annual salary is {salary_per_year}")
    print(f"The total annual savings are {savings}")

def expense(salary, rent, grocery, transportation, other):
    total_expense=salary+ rent+ grocery+ transportation+ other
    return total_expense

def remaining_balance(salary, total_expense):
    balance=salary-total_expense
    return balance

def annual_salary(salary):
    salary_per_year=salary*12
    return salary_per_year

def annual_savings(balance):
    savings= balance*12
    return savings

main()
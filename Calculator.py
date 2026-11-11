def main():
    number1=float(input("Enter a number: "))
    number2=float(input("Enter another number: "))
    addition= add(number1, number2)
    subtraction=subtract(number1, number2)
    multiplication=multiply(number1, number2)
    division=divide(number1, number2)
    print(f"The sum of {number1} and {number2} is {addition}")
    print(f"The difference of {number1} and {number2} is {subtraction}")
    print(f"The product of {number1} and {number2} is {multiplication}")
    print(f"The division of {number1} and {number2} results in {division}")
def add(number1, number2):
    addition=number1+number2
    return addition

def subtract(number1, number2):
    subtraction=number1-number2
    return subtraction

def multiply(number1, number2):
    multiplication=number1*number2
    return multiplication

def divide(number1, number2):
    division=number1/number2
    return division

main()
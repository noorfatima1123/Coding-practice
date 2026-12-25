number1=float(input("Enter a number: "))
number2=float(input("Enter another number: "))
operator=input("Enter operator: ")

match operator:
    case "+":
        print(number1+number2)
    case "-":
        print(number1-number2)
    case "*":
        print(number1*number2)
    case "/":
        if number2==0:
            print(f"{number1} cannot be divisible by 0")
        else:
            print(number1/number2)
    case "%":
        print(number1%number2)
    case _:
        print("Invalid Operator!")


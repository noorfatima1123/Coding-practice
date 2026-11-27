def main():
    weight=float(input("Enter your weight (in kgs): "))
    height=float(input("Enter your height (in meters): "))
    bmi_value=bmi(height, weight)

    print(f"The BMI Value is: {bmi_value}")

    if bmi_value<18.5:

        print(f"{bmi_value:.2f}: Underweight")
    elif bmi_value>18.5 and bmi_value<24.9:
        print(f"{bmi_value:.2f}: Normal weight")
    elif bmi_value>=25 and bmi_value<29.9:
        print(f"{bmi_value:.2f}: Overweight")
    else:
        print(f"{bmi_value:.2f}: Obesity")

def bmi(height, weight):
    bmi_value=weight/pow(height,2)
    return bmi_value
main()


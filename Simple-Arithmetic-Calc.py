# Python Simple Arithmetic Calc

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Enter a real number.")

operator = input("Enter an operator (+ - * /): ")
num1= get_number("Enter the 1st number: ")
num2= get_number("Enter the 2nd number: ")

if operator == "+":
    result = num1 + num2
    print(round(result, 3))
elif operator == "-":
    result = num1 - num2
    print(round(result, 3))
elif operator == "*":
    result = num1 * num2
    print(round(result, 3))
elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero.")
    else:
        result = num1 / num2
        print(round(result, 3))
else:
    print(f"{operator} is not valid operator ")
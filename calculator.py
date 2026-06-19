import os

# Function for Addition
def add(a, b):
    return a + b

# Function for Subtraction
def subtract(a, b):
    return a - b

# Function for Multiplication
def multiply(a, b):
    return a * b

# Function for Division
def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a / b

# Function to perform calculation
def calculate(num1, num2, operator):
    if operator == "+":
        return add(num1, num2)
    elif operator == "-":
        return subtract(num1, num2)
    elif operator == "*":
        return multiply(num1, num2)
    elif operator == "/":
        return divide(num1, num2)
    else:
        return "Invalid Operator!"

# Main Program
while True:
    print("\n==========================")
    print("     SIMPLE CALCULATOR")
    print("==========================")

    try:
        num1 = float(input("Enter First Number: "))
        num2 = float(input("Enter Second Number: "))
    except ValueError:
        print("Invalid Input! Please enter numbers only.")
        continue

    print("\nChoose Operation")
    print("+  Addition")
    print("-  Subtraction")
    print("*  Multiplication")
    print("/  Division")

    operator = input("Enter Operator: ")

    result = calculate(num1, num2, operator)

    print("\nResult =", result)

    print("\nMenu")
    print("1. New Calculation")
    print("2. Clear Screen")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        continue
    elif choice == "2":
        os.system('cls' if os.name == 'nt' else 'clear')
    elif choice == "3":
        print("Thank you for using the calculator!")
        break
    else:
        print("Invalid Choice!")
# Basic Calculator Program

# Ask the user for inputs
num1 = (input("Enter the first number: "))

num2 = (input("Enter the second number: "))

operator = input("Enter the operation (+, -, *, /): ")

# Perform the calculation based on the operator
if operator == '+':
  
  result = num1 + num2

  print(f"{num1} + {num2} = {result}")


elif operator == '-':

    result = num1 - num2

    print(f"{num1} - {num2} = {result}")

elif operator == '*': 

    result = num1 * num2

    print(f"{num1} * {num2} = {result}")

elif operator == '/':

    if num2 != 0:

        result = num1 / num2

        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operator! Please use +, -, *")
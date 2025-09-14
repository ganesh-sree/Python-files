print("Simple Division Calculator")
num1 = float(input("Enter first number:  "))
num2 = float(input("Enter second number: "))
if num2 != 0:
    result = num1 / num2
    print("The quotient is:", result)
else:
    print("Error: Cannot divide by zero.")
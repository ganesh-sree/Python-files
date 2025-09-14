print("Simple Modulus Calculator")
num1 = float(input("Enter first number:  "))
num2 = float(input("Enter second number: "))
if num2 != 0:
    result = num1 % num2
    print("The remainder is:", result)
else:
    print("Error: Cannot divide by zero.")
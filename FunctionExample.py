def add_numbers(a, b,c,d):
    return a + b, c * d
    

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
num4 = int(input("Enter fourth number: "))
result_add, _ = add_numbers(num1, num2, 0, 0)  # Only sum, dummy values for c and d
_, result_multification = add_numbers(0, 0, num3, num4)  # Only multiplication, dummy values for a and b
print("The sum is:", result_add)
print("The multification is:", result_multification)
print("The sum and multification is:", result_add, result_multification)

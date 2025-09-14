numbers = []

for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

print("All numbers entered:", numbers)
print("The largest number is:", max(numbers))
print("The smallest number is:", min(numbers))
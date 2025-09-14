count = int(input("How many numbers do you want to enter? "))
numbers = []

for i in range(count):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)

print("You entered:")
for num in numbers:
    print(num)
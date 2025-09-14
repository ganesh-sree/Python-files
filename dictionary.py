student = {}
student["name"] = input("Enter student name: ")
student["age"] = int(input("Enter student age: "))
student["grade"] = input("Enter student grade: ")

print("Student details:")
for key, value in student.items():
    print(key, ":", value)
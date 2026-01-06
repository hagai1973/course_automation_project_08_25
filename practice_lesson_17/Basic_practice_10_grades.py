

grades = [80, 95, 78, 88, 92, 67, 85, 90, 73, 100, 40, 60, 55, 45, 30]
counter = 0

for grade in grades:
    if grade >= 70:
        print(f"Grade: {grade} - Pass")
        counter += 1
    else:
        print(f"Grade: {grade} - Fail")

print(f"Total passing grades: {counter}")
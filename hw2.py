def calculate_grade(avg):
    if avg >= 90:
        return 'A'
    elif avg >= 80:
        return 'B'
    elif avg >= 70:
        return 'C'
    elif avg >= 60:
        return 'D'
    else:
        return 'F'

name = input("Enter student's name: ")
marks = []

for i in range(5):
    score = float(input(f"Enter mark for subject {i+1}: "))
    marks.append(score)

average = sum(marks) / 5
grade = calculate_grade(average)

print(f"\n{name}'s Average: {average:.2f}")
print(f"Grade: {grade}")
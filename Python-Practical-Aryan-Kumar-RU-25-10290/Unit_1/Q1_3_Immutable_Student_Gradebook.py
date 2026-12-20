# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 1
# Question Number: 1.3
# Immutable Student Gradebook Analytics

def letter_grade(percentage):
    if percentage >= 90: return "A"
    if percentage >= 75: return "B"
    if percentage >= 60: return "C"
    if percentage >= 40: return "D"
    return "F"

def main():
    students = []
    n = int(input("Enter number of students: "))
    if n <= 0:
        print("Number of students must be positive.")
        return

    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = input("Roll number: ").strip()
        name = input("Name: ").strip()
        marks = []
        for subject in range(1, 5):
            while True:
                try:
                    mark = float(input(f"Subject {subject} marks (0-100): "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    print("Marks must be between 0 and 100.")
                except ValueError:
                    print("Enter a valid number.")
        # Nested tuple: (roll_no, name, (m1, m2, m3, m4))
        students.append((roll, name, tuple(marks)))

    gradebook = tuple(students)
    results = []
    subject_totals = [0.0] * 4
    passed_all = 0

    print("\n--- STUDENT GRADEBOOK ---")
    for roll, name, marks in gradebook:  # tuple unpacking
        total = sum(marks)
        percentage = total / 4
        grade = letter_grade(percentage)
        results.append((name, total, percentage, grade))
        for i, mark in enumerate(marks):
            subject_totals[i] += mark
        if all(mark >= 40 for mark in marks):
            passed_all += 1
        print(f"{roll:<12} {name:<18} Total={total:6.1f}/400 "
              f"Percentage={percentage:6.2f}% Grade={grade}")

    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    averages = tuple(total / n for total in subject_totals)
    ranked_names = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))

    print("\nClass topper:", topper[0], f"({topper[2]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[2]:.2f}%)")
    print("Subject-wise averages:", tuple(round(x, 2) for x in averages))
    print("Students passing all subjects:", passed_all)
    print("Ranked tuple of names:", ranked_names)

if __name__ == "__main__":
    main()

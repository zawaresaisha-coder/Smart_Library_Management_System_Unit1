"""
Student Record and Academic Management System
Unit 1 - Computational Thinking and Basic Programming

Console-based prototype demonstrating student records, searching,
average marks, grade calculation, attendance, and menu-driven control.
"""

students = []


def calculate_average(marks):
    """Return the arithmetic average of a non-empty list of marks."""
    return sum(marks) / len(marks) if marks else 0.0


def calculate_grade(average):
    """Assign a simple grade based on the average percentage."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def find_student(roll_number):
    """Find and return a student record by roll number, or None."""
    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            return student
    return None


def add_student():
    print("\n--- Add Student Record ---")
    roll = input("Enter roll number: ").strip()
    if not roll:
        print("Error: Roll number cannot be empty.")
        return
    if find_student(roll):
        print("Error: This roll number already exists.")
        return

    name = input("Enter student name: ").strip()
    department = input("Enter department: ").strip()
    semester_text = input("Enter semester: ").strip()

    if not name or not department:
        print("Error: Name and department cannot be empty.")
        return

    try:
        semester = int(semester_text)
        if semester <= 0:
            raise ValueError
        marks_count = int(input("How many subject marks? ").strip())
        if marks_count <= 0:
            raise ValueError
        marks = []
        for index in range(marks_count):
            mark = float(input(f"Enter marks for subject {index + 1} (0-100): ").strip())
            if not 0 <= mark <= 100:
                print("Error: Marks must be between 0 and 100.")
                return
            marks.append(mark)
        attendance = float(input("Enter attendance percentage (0-100): ").strip())
        if not 0 <= attendance <= 100:
            print("Error: Attendance must be between 0 and 100.")
            return
    except ValueError:
        print("Error: Enter valid positive numbers; marks and attendance must be 0-100.")
        return

    average = calculate_average(marks)
    students.append({
        "roll_number": roll,
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "average": average,
        "grade": calculate_grade(average),
        "attendance": attendance
    })
    print(f"Student '{name}' added successfully.")


def display_students():
    print("\n--- All Student Records ---")
    if not students:
        print("No student records available.")
        return
    print(f"{'Roll No.':<12}{'Name':<22}{'Department':<16}{'Sem':<6}"
          f"{'Average':<10}{'Grade':<8}{'Attendance':<12}")
    print("-" * 86)
    for s in students:
        print(f"{s['roll_number']:<12}{s['name']:<22}{s['department']:<16}"
              f"{s['semester']:<6}{s['average']:<10.2f}{s['grade']:<8}"
              f"{s['attendance']:<12.1f}")


def search_student():
    print("\n--- Search Student ---")
    roll = input("Enter roll number: ").strip()
    student = find_student(roll)
    if not student:
        print("No student found with that roll number.")
        return
    print_student_details(student)


def print_student_details(s):
    print("\nStudent Details")
    print(f"Roll Number : {s['roll_number']}")
    print(f"Name        : {s['name']}")
    print(f"Department  : {s['department']}")
    print(f"Semester    : {s['semester']}")
    print(f"Subject Marks: {', '.join(str(m) for m in s['marks'])}")
    print(f"Average     : {s['average']:.2f}")
    print(f"Grade       : {s['grade']}")
    print(f"Attendance  : {s['attendance']:.1f}%")


def show_grade():
    print("\n--- Grade Calculation ---")
    roll = input("Enter roll number: ").strip()
    student = find_student(roll)
    if not student:
        print("No student found with that roll number.")
        return
    print(f"Average: {student['average']:.2f}%")
    print(f"Grade: {student['grade']}")


def show_menu():
    print("\n===== STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM =====")
    print("1. Add Student Information")
    print("2. Display All Student Records")
    print("3. Search Student Details")
    print("4. Calculate Average and Display Grade")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            show_grade()
        elif choice == "5":
            print("Thank you for using the Student Record Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()

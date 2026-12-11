# Student Management System
# Features: Add, View, Search, Update, Delete student records.
# Records are stored permanently in students.csv.

import csv
from pathlib import Path

FILE_NAME = Path("students.csv")
FIELD_NAMES = ["roll_no", "name", "course", "marks"]


def load_students():
    """Read student records from the CSV file."""
    if not FILE_NAME.exists():
        return []
    try:
        with FILE_NAME.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except (OSError, csv.Error) as error:
        print("Error reading records:", error)
        return []


def save_students(students):
    """Save student records to the CSV file."""
    try:
        with FILE_NAME.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()
            writer.writerows(students)
        return True
    except (OSError, csv.Error) as error:
        print("Error saving records:", error)
        return False


def add_student():
    students = load_students()
    roll_no = input("Enter roll number: ").strip()

    if not roll_no:
        print("Roll number cannot be empty.")
        return
    if any(s["roll_no"] == roll_no for s in students):
        print("This roll number already exists.")
        return

    name = input("Enter student name: ").strip()
    course = input("Enter course: ").strip()
    if not name or not course:
        print("Name and course cannot be empty.")
        return

    try:
        marks = float(input("Enter marks (0-100): "))
        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid marks. Enter a number.")
        return

    students.append({
        "roll_no": roll_no,
        "name": name,
        "course": course,
        "marks": str(marks)
    })
    if save_students(students):
        print("Student added successfully!")


def view_students():
    students = load_students()
    if not students:
        print("No student records found.")
        return

    print("\\n" + "-" * 70)
    print("{:<12} {:<22} {:<22} {:<10}".format(
        "Roll No", "Name", "Course", "Marks"))
    print("-" * 70)
    for s in students:
        print("{:<12} {:<22} {:<22} {:<10}".format(
            s["roll_no"], s["name"], s["course"], s["marks"]))
    print("-" * 70)


def search_student():
    roll_no = input("Enter roll number to search: ").strip()
    for s in load_students():
        if s["roll_no"] == roll_no:
            print("\\nStudent Found")
            print("Roll Number:", s["roll_no"])
            print("Name:", s["name"])
            print("Course:", s["course"])
            print("Marks:", s["marks"])
            return
    print("Student record not found.")


def update_student():
    roll_no = input("Enter roll number to update: ").strip()
    students = load_students()

    for s in students:
        if s["roll_no"] == roll_no:
            print("Leave a field blank to keep its current value.")
            name = input(f"New name [{s['name']}]: ").strip()
            course = input(f"New course [{s['course']}]: ").strip()
            marks = input(f"New marks [{s['marks']}]: ").strip()

            if name:
                s["name"] = name
            if course:
                s["course"] = course
            if marks:
                try:
                    value = float(marks)
                    if not 0 <= value <= 100:
                        print("Marks must be between 0 and 100.")
                        return
                    s["marks"] = str(value)
                except ValueError:
                    print("Invalid marks. Update cancelled.")
                    return

            if save_students(students):
                print("Student updated successfully!")
            return

    print("Student record not found.")


def delete_student():
    roll_no = input("Enter roll number to delete: ").strip()
    students = load_students()
    updated = [s for s in students if s["roll_no"] != roll_no]

    if len(updated) == len(students):
        print("Student record not found.")
    elif save_students(updated):
        print("Student deleted successfully!")


def main():
    while True:
        print("\\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice (1-6): "))
        except ValueError:
            print("Invalid input. Enter a number from 1 to 6.")
            continue

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            update_student()
        elif choice == 5:
            delete_student()
        elif choice == 6:
            print("Thank you for using Student Management System!")
            break
        else:
            print("Please select a valid option.")


if __name__ == "__main__":
    main()

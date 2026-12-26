import csv
import os
import numpy as np

FILE_NAME = "students_fee_data.csv"

def load_students():
    """Read student records from the CSV file."""
    students = []
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append(row)
    except FileNotFoundError:
        print("CSV file not found. Keep students_fee_data.csv in the same folder.")
    return students


def save_students(students):
    """Save all student records back into the CSV file."""
    fieldnames = [
        "student_id", "name", "roll_number", "class_name",
        "total_fee", "paid_fee", "scholarship_amount"
    ]
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)


def get_balance(student):
    total_fee = float(student["total_fee"])
    paid_fee = float(student["paid_fee"])
    scholarship = float(student["scholarship_amount"])
    return max(0, total_fee - paid_fee - scholarship)


def verify_student(student):
    """Use if / elif / else to verify the fee status."""
    balance = get_balance(student)

    if balance == 0:
        return "Fee fully paid"
    elif float(student["paid_fee"]) > 0:
        return "Partially paid / balance pending"
    else:
        return "Fee not paid"


def show_all_students(students):
    if not students:
        print("No student records found.")
        return

    # NumPy is used to process numeric fee data.
    balances = np.array([get_balance(s) for s in students], dtype=float)
    total_pending = np.sum(balances)

    print("\n--- STUDENT FEE DETAILS ---")
    for index, student in enumerate(students):
        print(
            f'ID: {student["student_id"]} | Name: {student["name"]} | '
            f'Roll No: {student["roll_number"]} | '
            f'Balance: Rs. {balances[index]:,.2f} | '
            f'Status: {verify_student(student)}'
        )
    print(f"\nTotal pending fee: Rs. {total_pending:,.2f}")


def make_paid_and_balance_lists(students):
    # These are the two requested empty lists.
    paid = []
    balance = []

    for student in students:
        if get_balance(student) == 0:
            paid.append(student)
        else:
            balance.append(student)

    print("\nStudents in paid[]:")
    for student in paid:
        print(student["name"], "-", student["roll_number"])

    print("\nStudents in balance[]:")
    for student in balance:
        print(student["name"], "-", student["roll_number"],
              "- Pending: Rs.", f'{get_balance(student):,.2f}')

    return paid, balance


def search_student(students):
    search_value = input("Enter student name, student ID, or roll number: ").strip().lower()

    found = False
    for student in students:
        if (search_value == student["name"].lower()
                or search_value == student["student_id"].lower()
                or search_value == student["roll_number"].lower()):
            print("\nStudent found:")
            print("Name:", student["name"])
            print("Student ID:", student["student_id"])
            print("Roll Number:", student["roll_number"])
            print("Class:", student["class_name"])
            print("Total Fee: Rs.", student["total_fee"])
            print("Paid Fee: Rs.", student["paid_fee"])
            print("Scholarship: Rs.", student["scholarship_amount"])
            print("Remaining Balance: Rs.", f'{get_balance(student):,.2f}')
            print("Status:", verify_student(student))
            found = True

    if not found:
        print("Student not found. Check the name, ID, or roll number.")


def add_scholarship(students):
    print("\n--- ADD SCHOLARSHIP ---")
    student_id = input("Enter student ID: ").strip()

    # Find the student by ID.
    student = None
    for record in students:
        if record["student_id"] == student_id:
            student = record
            break

    if student is None:
        print("Student ID not found. Add the student first or check the ID.")
        return

    print("Selected student:", student["name"])
    try:
        amount = float(input("Enter scholarship amount (Rs.): "))
        if amount <= 0:
            print("Scholarship amount must be greater than zero.")
            return

        total_fee = float(student["total_fee"])
        already_paid = float(student["paid_fee"])
        current_scholarship = float(student["scholarship_amount"])
        remaining_before = max(0, total_fee - already_paid - current_scholarship)

        if amount > remaining_before:
            print("Scholarship cannot be greater than the student's remaining fee.")
            return
        else:
            student["scholarship_amount"] = str(current_scholarship + amount)
            save_students(students)
            print("Scholarship added successfully.")
            print("New remaining balance: Rs.", f'{get_balance(student):,.2f}')

    except ValueError:
        print("Please enter a valid number.")


def add_student(students):
    print("\n--- ADD NEW STUDENT ---")
    student_id = input("Student ID: ").strip()

    for student in students:
        if student["student_id"] == student_id:
            print("This student ID already exists.")
            return

    name = input("Student name: ").strip()
    roll_number = input("Roll number: ").strip()
    class_name = input("Class / program: ").strip()

    try:
        total_fee = float(input("Total fee (Rs.): "))
        paid_fee = float(input("Fee paid (Rs.): "))

        if total_fee <= 0 or paid_fee < 0 or paid_fee > total_fee:
            print("Invalid fee amounts. Please check the values.")
            return
        else:
            new_student = {
                "student_id": student_id,
                "name": name,
                "roll_number": roll_number,
                "class_name": class_name,
                "total_fee": str(total_fee),
                "paid_fee": str(paid_fee),
                "scholarship_amount": "0"
            }
            students.append(new_student)
            save_students(students)
            print("Student added successfully.")

    except ValueError:
        print("Please enter valid numbers for the fee amounts.")


def main():
    students = load_students()

    while True:
        print("\n========== FEE MANAGEMENT SYSTEM ==========")
        print("1. Display all student fee details")
        print("2. Search student by name / ID / roll number")
        print("3. Show paid[] and balance[] lists")
        print("4. Add scholarship to a student")
        print("5. Add a new student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            show_all_students(students)
        elif choice == "2":
            search_student(students)
        elif choice == "3":
            make_paid_and_balance_lists(students)
        elif choice == "4":
            add_scholarship(students)
        elif choice == "5":
            add_student(students)
        elif choice == "6":
            print("Thank you for using the Fee Management System.")
            break
        else:
            print("Invalid choice. Please select from 1 to 6.")


if __name__ == "__main__":
    main()

import json
import os

SUBJECTS = ["Mathematics", "Physics", "Programming", "English", "Electrical"]
FILE_NAME = "students.json"


# Load student records
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


# Save student records
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Calculate result
def calculate_result(marks):

    total = sum(marks)
    percentage = total / len(marks)

    if any(mark < 40 for mark in marks):
        grade = "F (Fail)"
    elif percentage >= 90:
        grade = "O (Outstanding)"
    elif percentage >= 80:
        grade = "A+"
    elif percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "D"

    return total, percentage, grade


# Add student
def add_student(students):

    print("\n----- ADD STUDENT -----")

    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:
            print("Roll number already exists!")
            return

    name = input("Enter Student Name: ")

    marks = []

    for subject in SUBJECTS:

        while True:
            try:
                mark = float(input("Enter marks in " + subject + ": "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    total, percentage, grade = calculate_result(marks)

    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": round(percentage, 2),
        "grade": grade
    }

    students.append(student)

    save_students(students)

    print("\nStudent Added Successfully!")


# Display all students
def view_students(students):

    print("\n----- STUDENT RECORDS -----")

    if len(students) == 0:
        print("No student records found.")
        return

    for student in students:

        print("\nRoll Number:", student["roll"])
        print("Name:", student["name"])
        print("Total Marks:", student["total"], "/ 500")
        print("Percentage:", student["percentage"], "%")
        print("Grade:", student["grade"])
        print("--------------------------")


# Search student
def search_student(students):

    roll = input("\nEnter Roll Number to Search: ")

    for student in students:

        if student["roll"] == roll:

            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks:", student["marks"])
            print("Total:", student["total"])
            print("Percentage:", student["percentage"], "%")
            print("Grade:", student["grade"])

            return

    print("Student Not Found!")


# Delete student
def delete_student(students):

    roll = input("\nEnter Roll Number to Delete: ")

    for student in students:

        if student["roll"] == roll:

            students.remove(student)

            save_students(students)

            print("Student Deleted Successfully!")
            return

    print("Student Not Found!")


# Main program
def main():

    students = load_students()

    while True:

        print("\n===================================")
        print("   STUDENT RESULT MANAGEMENT SYSTEM")
        print("===================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":

            add_student(students)

        elif choice == "2":

            view_students(students)

        elif choice == "3":

            search_student(students)

        elif choice == "4":

            delete_student(students)

        elif choice == "5":

            print("\nThank You for Using the System!")
            break

        else:

            print("Invalid Choice! Try Again.")


# Run program
if __name__ == "__main__":
    main()
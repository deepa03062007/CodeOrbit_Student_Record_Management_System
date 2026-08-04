# --------------------------------------------
# Student Record Management System
# Language : Python
# Storage  : JSON File
# Description:
# A Command-Line Interface (CLI) application
# to manage student records.
# --------------------------------------------

import json
import os


# Function to load student data from JSON file
def load_students():
    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            return json.load(file)
    return []


# Function to save student data into JSON file
def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# Function to add a new student
def add_student():
    students = load_students()

    while True:
        roll_no = input("Enter Roll Number: ").strip()
        if roll_no:
            break
        print("Roll Number cannot be empty!")

    # Check if roll number already exists
    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll Number already exists!")
            return

    while True:
        name = input("Enter Name: ").strip()
        if name:
            break
        print("Name cannot be empty!")

    while True:
        age = input("Enter Age: ").strip()
        if age.isdigit():
            break
        print("Invalid age! Please enter numbers only.")

    while True:
        course = input("Enter Course: ").strip()
        if course:
            break
        print("Course cannot be empty!")

    student = {
        "roll_no": roll_no,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    save_students(students)

    print("\nStudent added successfully!")


# Function to view all students
def view_students():
    students = load_students()

    if len(students) == 0:
        print("\nNo student records found!")
        return

    print("\n========== Student Records ==========")

    for student in students:
        print(f"Roll No : {student['roll_no']}")
        print(f"Name    : {student['name']}")
        print(f"Age     : {student['age']}")
        print(f"Course  : {student['course']}")
        print("-" * 30)


# Function to search a student
def search_student():
    students = load_students()

    roll_no = input("Enter Roll Number to Search: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("\n===== Student Found =====")
            print(f"Roll No : {student['roll_no']}")
            print(f"Name    : {student['name']}")
            print(f"Age     : {student['age']}")
            print(f"Course  : {student['course']}")
            return

    print("\nStudent not found!")


# Function to update student details
def update_student():
    students = load_students()

    roll_no = input("Enter Roll Number to Update: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:

            print("\nLeave a field blank to keep the current value.")

            name = input(f"Enter New Name ({student['name']}): ").strip()
            if name:
                student["name"] = name

            while True:
                age = input(f"Enter New Age ({student['age']}): ").strip()

                if age == "":
                    break

                if age.isdigit():
                    student["age"] = age
                    break

                print("Invalid age! Please enter numbers only.")

            course = input(f"Enter New Course ({student['course']}): ").strip()
            if course:
                student["course"] = course

            save_students(students)

            print("\nStudent updated successfully!")
            return

    print("\nStudent not found!")


# Function to delete a student
def delete_student():
    students = load_students()

    roll_no = input("Enter Roll Number to Delete: ").strip()

    for i, student in enumerate(students):
        if student["roll_no"] == roll_no:

            confirm = input(
                f"Are you sure you want to delete {student['name']}? (y/n): "
            ).lower()

            if confirm == "y":
                del students[i]
                save_students(students)
                print("\nStudent deleted successfully!")
            else:
                print("\nDeletion cancelled.")

            return

    print("\nStudent not found!")


# Main Program
while True:

    print("\n===================================")
    print(" STUDENT RECORD MANAGEMENT SYSTEM")
    print("===================================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("\n===================================")
        print(" Thank You for Using")
        print(" Student Record Management System")
        print("===================================")
        break

    else:
        print("\nInvalid choice! Please try again.")
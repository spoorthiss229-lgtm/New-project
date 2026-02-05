# Student Management System
# Created by Spoorthi

students = {}

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    students[roll] = {"Name": name, "Marks": marks}
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No student records found.\n")
    else:
        print("\nStudent Records:")
        for roll, details in students.items():
            print(f"Roll: {roll}, Name: {details['Name']}, Marks: {details['Marks']}")
        print()

def delete_student():
    roll = input("Enter Roll Number to delete: ")
    if roll in students:
        del students[roll]
        print("Student deleted successfully!\n")
    else:
        print("Student not found!\n")

while True:
    print("---- Student Management System ----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        print("Thank you for using the system!")
        break
    else:
        print("Invalid choice. Please try again.\n")

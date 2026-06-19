students = []

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll_no = input("Enter roll number: ")

        student = {
            "name": name,
            "roll_no": roll_no
        }

        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No students found.")
        else:
            print("\nStudent List:")
            for student in students:
                print(f"Name: {student['name']}, Roll No: {student['roll_no']}")

    elif choice == "3":
        search_name = input("Enter student name to search: ")

        found = False
        for student in students:
            if student["name"].lower() == search_name.lower():
                print("Student Found!")
                print(f"Name: {student['name']}")
                print(f"Roll No: {student['roll_no']}")
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "4":
        delete_name = input("Enter student name to delete: ")

        found = False
        for student in students:
            if student["name"].lower() == delete_name.lower():
                students.remove(student)
                print("Student deleted successfully!")
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
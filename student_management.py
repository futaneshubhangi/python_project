students = []

def add_student():
    id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    grade = input("Enter Grade: ")
    students.append({"ID": id, "Name": name, "Age": age, "Course": course, "Grade": grade})
    print("Student added successfully.\n")

def view_students():
    if not students:
        print("No students found.\n")
        return
    for s in students:
        print(f"ID: {s['ID']}, Name: {s['Name']}, Age: {s['Age']}, Course: {s['Course']}, Grade: {s['Grade']}")
    print()

def update_student():
    id = input("Enter Student ID to update: ")
    for s in students:
        if s["ID"] == id:
            s["Name"] = input("Enter new Name: ")
            s["Age"] = input("Enter new Age: ")
            s["Course"] = input("Enter new Course: ")
            s["Grade"] = input("Enter new Grade: ")
            print("Student updated successfully.\n")
            return
    print("Student not found.\n")

def delete_student():
    id = input("Enter Student ID to delete: ")
    for i, s in enumerate(students):
        if s["ID"] == id:
            students.pop(i)
            print("Student deleted successfully.\n")
            return
    print("Student not found.\n")

def menu():
    while True:
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter choice: ")
        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    menu()
List_students = ["Artur", "Kauan"]
Sair = False

def register_student():
    try:
        student = input("Enter the student's name: ").strip()
        if not student: 
            raise ValueError("Name cannot be empty.")
        elif student in List_students:
            raise ValueError("Student is already registered.")
        elif student.isnumeric():
            raise ValueError("Name cannot be a number.")
        List_students.append(student)
        print(f"Student {student} has been registered successfully.")
    except ValueError as e:
        print(f"Error: {e}")

def view_students(List_students):
    try:
        if not List_students:
            raise ValueError("No students registered yet.")
        List_students = sorted(List_students)
        print("Student list:", List_students)
    except ValueError as e:
        print(f"Error: {e}")

def delete_student(name):
    try:
        if not name:
            raise ValueError("Name cannot be empty.")
        if name not in List_students:
            raise LookupError("Student not found.")
        List_students.remove(name)
        print(f"Student {name} has been removed.")
        print("Updated list:", List_students)
    except (ValueError, LookupError) as e:
        print(f"Error: {e}")

while not Sair:
    try:
        option = int(input(
            "\n------ menu ------ \n"
            "1 - Register new student \n"
            "2 - View student list \n"
            "3 - Delete student \n"
            "4 - Exit \n"
            "Enter the option for the action: "
        ))

        match option:
            case 1:
                register_student()
            case 2:
                view_students(List_students)
            case 3:
                delete_student(input("Enter the student's name to delete: ").strip())
            case 4:
                print("Exiting program...")
                Sair = True
            case _:
                print("Invalid option. Please try again.")

    except ValueError:
        print("Error: Please enter a valid number.")
    except Exception as e:
        print(f"Unexpected error: {e}")

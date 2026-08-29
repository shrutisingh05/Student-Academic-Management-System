from department import department_menu
from student import student_menu
from course import course_menu
from enrollment import enrollment_menu
from marks import marks_menu
from attendance import attendance_menu
from assessment import assessment_menu
from reports import reports_menu
def main():
    while True:
        print("\n========================================")
        print("   STUDENT ACADEMIC MANAGEMENT SYSTEM")
        print("========================================")
        print("1. Department Management")
        print("2. Student Management")
        print("3. Course Management")
        print("4. Enrollment Management")
        print("5. Marks Management")
        print("6. Attendance Management")
        print("7. Assessment Management")
        print("8. Reports")
        print("9. Exit")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            department_menu()

        elif choice == "2":
            student_menu()

        elif choice == "3":
            course_menu()

        elif choice == "4":
            enrollment_menu()

        elif choice == "5":
            marks_menu()

        elif choice == "6":
            attendance_menu()
            
        elif choice == "7":
            assessment_menu()
            
        elif choice == "8":
            reports_menu()

        elif choice == "9":
            print("\nExiting application...")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 9.")


if __name__ == "__main__":
    main()
from database import get_connection


def add_student():
    print("\n========== ADD STUDENT ==========")

    roll_number = input("Roll number: ").strip()
    first_name = input("First name: ").strip()
    last_name = input("Last name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone: ").strip()
    date_of_birth = input("Date of birth (YYYY-MM-DD): ").strip()
    gender = input("Gender: ").strip()
    department_id = input("Department ID: ").strip()
    admission_year = input("Admission year: ").strip()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO students
            (roll_number, first_name, last_name, email, phone,
             date_of_birth, gender, department_id, admission_year)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            roll_number,
            first_name,
            last_name,
            email,
            phone,
            date_of_birth,
            gender,
            int(department_id),
            int(admission_year)
        )

        cursor.execute(query, values)
        connection.commit()

        print("Student added successfully.")

    except Exception as e:
        connection.rollback()
        print(f"Error adding student: {e}")

    finally:
        cursor.close()
        connection.close()


def view_students():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                s.student_id,
                s.roll_number,
                CONCAT(s.first_name, ' ', COALESCE(s.last_name, '')) AS student_name,
                s.email,
                d.department_code,
                d.department_name,
                s.admission_year
            FROM students s
            JOIN departments d
                ON s.department_id = d.department_id
            ORDER BY s.student_id
        """

        cursor.execute(query)
        students = cursor.fetchall()

        if not students:
            print("\nNo students found.")
            return

        print("\n================ STUDENTS ================")

        for student in students:
            print(f"ID: {student[0]}")
            print(f"Roll Number: {student[1]}")
            print(f"Name: {student[2]}")
            print(f"Email: {student[3]}")
            print(f"Department: {student[4]} - {student[5]}")
            print(f"Admission Year: {student[6]}")
            print("------------------------------------------")

    except Exception as e:
        print(f"Error fetching students: {e}")

    finally:
        cursor.close()
        connection.close()


def search_student():
    search = input("\nEnter roll number or name: ").strip()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                s.student_id,
                s.roll_number,
                CONCAT(s.first_name, ' ', COALESCE(s.last_name, '')) AS student_name,
                s.email,
                d.department_name
            FROM students s
            JOIN departments d
                ON s.department_id = d.department_id
            WHERE s.roll_number LIKE %s
               OR s.first_name LIKE %s
               OR s.last_name LIKE %s
        """

        pattern = f"%{search}%"
        cursor.execute(query, (pattern, pattern, pattern))

        students = cursor.fetchall()

        if not students:
            print("No matching students found.")
            return

        print("\n============== SEARCH RESULTS ==============")

        for student in students:
            print(f"ID: {student[0]}")
            print(f"Roll Number: {student[1]}")
            print(f"Name: {student[2]}")
            print(f"Email: {student[3]}")
            print(f"Department: {student[4]}")
            print("--------------------------------------------")

    except Exception as e:
        print(f"Error searching students: {e}")

    finally:
        cursor.close()
        connection.close()
def update_student():
    roll_number = input("\nEnter roll number of student to update: ").strip()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT student_id FROM students WHERE roll_number = %s",
            (roll_number,)
        )

        student = cursor.fetchone()

        if not student:
            print("Student not found.")
            return

        student_id = student[0]

        first_name = input("New first name: ").strip()
        last_name = input("New last name: ").strip()
        email = input("New email: ").strip()
        phone = input("New phone: ").strip()

        query = """
            UPDATE students
            SET first_name = %s,
                last_name = %s,
                email = %s,
                phone = %s
            WHERE student_id = %s
        """

        cursor.execute(
            query,
            (first_name, last_name, email, phone, student_id)
        )

        connection.commit()

        print("Student updated successfully.")

    except Exception as e:
        connection.rollback()
        print(f"Error updating student: {e}")

    finally:
        cursor.close()
        connection.close()

def delete_student():
    roll_number = input("\nEnter roll number of student to delete: ").strip()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT student_id FROM students WHERE roll_number = %s",
            (roll_number,)
        )

        student = cursor.fetchone()

        if not student:
            print("Student not found.")
            return

        confirm = input(
            "Are you sure you want to delete this student? (yes/no): "
        ).strip().lower()

        if confirm != "yes":
            print("Deletion cancelled.")
            return

        cursor.execute(
            "DELETE FROM students WHERE student_id = %s",
            (student[0],)
        )

        connection.commit()

        print("Student deleted successfully.")

    except Exception as e:
        connection.rollback()
        print(f"Error deleting student: {e}")

    finally:
        cursor.close()
        connection.close()
def student_menu():
    while True:
        print("\n========================================")
        print("          STUDENT MANAGEMENT")
        print("========================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Back to Main Menu")
        print("========================================")

        choice = input("Enter your choice: ").strip()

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
         break

        else:
         print("Invalid choice. Please try again.")
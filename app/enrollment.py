from database import get_connection


def enroll_student():
    print("\n========== ENROLL STUDENT ==========")

    try:
        student_id = int(input("Student ID: ").strip())
        course_id = int(input("Course ID: ").strip())
    except ValueError:
        print("Student ID and Course ID must be valid numbers.")
        return

    enrollment_date = input("Enrollment date (YYYY-MM-DD): ").strip()
    semester = input("Semester: ").strip()
    academic_year = input("Academic year (YYYY-YYYY): ").strip()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT student_id FROM students WHERE student_id = %s",
            (student_id,)
        )

        if not cursor.fetchone():
            print("Student not found.")
            return

        cursor.execute(
            "SELECT course_id FROM courses WHERE course_id = %s",
            (course_id,)
        )

        if not cursor.fetchone():
            print("Course not found.")
            return

        cursor.execute(
            """
            SELECT student_id
            FROM enrollments
            WHERE student_id = %s
            AND course_id = %s
            AND semester = %s
            AND academic_year = %s
            """,
            (student_id, course_id, semester, academic_year)
        )

        if cursor.fetchone():
            print("Student is already enrolled in this course.")
            return

        cursor.execute(
            """
            INSERT INTO enrollments
            (student_id, course_id, enrollment_date, semester, academic_year)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                student_id,
                course_id,
                enrollment_date,
                semester,
                academic_year
            )
        )

        connection.commit()
        print("Student enrolled successfully.")

    except Exception as e:
        connection.rollback()
        print(f"Error enrolling student: {e}")

    finally:
        cursor.close()
        connection.close()


def view_enrollments():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                e.enrollment_id,
                s.roll_number,
                CONCAT(s.first_name, ' ', COALESCE(s.last_name, '')),
                c.course_code,
                c.course_name,
                e.semester,
                e.academic_year,
                e.status
            FROM enrollments e
            JOIN students s ON e.student_id = s.student_id
            JOIN courses c ON e.course_id = c.course_id
            ORDER BY e.enrollment_id
        """

        cursor.execute(query)
        enrollments = cursor.fetchall()

        if not enrollments:
            print("\nNo enrollments found.")
            return

        print("\n================ ENROLLMENTS ================")

        for e in enrollments:
            print(f"ID: {e[0]}")
            print(f"Student: {e[1]} - {e[2]}")
            print(f"Course: {e[3]} - {e[4]}")
            print(f"Semester: {e[5]}")
            print(f"Academic Year: {e[6]}")
            print(f"Status: {e[7]}")
            print("---------------------------------------------")

    except Exception as e:
        print(f"Error fetching enrollments: {e}")

    finally:
        cursor.close()
        connection.close()


def enrollment_menu():
    while True:
        print("\n========================================")
        print("         ENROLLMENT MANAGEMENT")
        print("========================================")
        print("1. Enroll Student")
        print("2. View Enrollments")
        print("3. Back to Main Menu")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            enroll_student()
        elif choice == "2":
            view_enrollments()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")
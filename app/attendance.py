from database import get_connection


def mark_attendance():
    print("\n========== MARK ATTENDANCE ==========")

    try:
        student_id = int(input("Student ID: ").strip())
        course_id = int(input("Course ID: ").strip())
    except ValueError:
        print("Student ID and Course ID must be valid numbers.")
        return

    attendance_date = input("Date (YYYY-MM-DD): ").strip()
    status = input("Status (Present/Absent): ").strip().capitalize()

    if status not in ("Present", "Absent"):
        print("Invalid status. Please enter Present or Absent.")
        return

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
            FROM attendance
            WHERE student_id = %s
            AND course_id = %s
            AND attendance_date = %s
            """,
            (student_id, course_id, attendance_date)
        )

        if cursor.fetchone():
            print("Attendance already exists for this student, course and date.")
            return

        cursor.execute(
            """
            INSERT INTO attendance
            (student_id, course_id, attendance_date, status)
            VALUES (%s, %s, %s, %s)
            """,
            (student_id, course_id, attendance_date, status)
        )

        connection.commit()
        print("Attendance recorded successfully.")

    except Exception as e:
        connection.rollback()
        print(f"Error recording attendance: {e}")

    finally:
        cursor.close()
        connection.close()


def view_attendance():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                a.attendance_id,
                s.roll_number,
                CONCAT(s.first_name, ' ', COALESCE(s.last_name, '')),
                c.course_code,
                a.attendance_date,
                a.status
            FROM attendance a
            JOIN students s ON a.student_id = s.student_id
            JOIN courses c ON a.course_id = c.course_id
            ORDER BY a.attendance_date DESC
        """

        cursor.execute(query)
        records = cursor.fetchall()

        if not records:
            print("\nNo attendance records found.")
            return

        print("\n================ ATTENDANCE ================")

        for record in records:
            print(f"ID: {record[0]}")
            print(f"Student: {record[1]} - {record[2]}")
            print(f"Course: {record[3]}")
            print(f"Date: {record[4]}")
            print(f"Status: {record[5]}")
            print("--------------------------------------------")

    except Exception as e:
        print(f"Error fetching attendance: {e}")

    finally:
        cursor.close()
        connection.close()


def attendance_menu():
    while True:
        print("\n========================================")
        print("         ATTENDANCE MANAGEMENT")
        print("========================================")
        print("1. Mark Attendance")
        print("2. View Attendance")
        print("3. Back to Main Menu")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            mark_attendance()

        elif choice == "2":
            view_attendance()

        elif choice == "3":
            break

        else:
            print("Invalid choice. Please try again.")
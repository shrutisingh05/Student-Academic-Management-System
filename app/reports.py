from database import get_connection


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def student_report():
    student_id = input("\nEnter Student ID: ").strip()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        student_query = """
            SELECT
                s.student_id,
                s.roll_number,
                CONCAT(s.first_name, ' ', COALESCE(s.last_name, '')),
                s.email,
                d.department_code,
                d.department_name
            FROM students s
            JOIN departments d
                ON s.department_id = d.department_id
            WHERE s.student_id = %s
        """

        cursor.execute(student_query, (int(student_id),))
        student = cursor.fetchone()

        if not student:
            print("Student not found.")
            return

        print("\n========================================")
        print("          STUDENT ACADEMIC REPORT")
        print("========================================")
        print(f"Student ID: {student[0]}")
        print(f"Roll Number: {student[1]}")
        print(f"Name: {student[2]}")
        print(f"Email: {student[3]}")
        print(f"Department: {student[4]} - {student[5]}")

        marks_query = """
            SELECT
                c.course_code,
                c.course_name,
                COALESCE(SUM(m.marks_obtained), 0),
                COALESCE(SUM(a.max_marks), 0)
            FROM enrollments e
            JOIN courses c
                ON e.course_id = c.course_id
            LEFT JOIN assessments a
                ON c.course_id = a.course_id
            LEFT JOIN marks m
                ON a.assessment_id = m.assessment_id
                AND m.student_id = e.student_id
            WHERE e.student_id = %s
            GROUP BY c.course_id, c.course_code, c.course_name
            ORDER BY c.course_code
        """

        cursor.execute(marks_query, (int(student_id),))
        courses = cursor.fetchall()

        print("\n--------------- ACADEMIC PERFORMANCE ---------------")

        if not courses:
            print("No course records found.")
        else:
            total_obtained = 0
            total_maximum = 0

            for course in courses:
                course_code = course[0]
                course_name = course[1]
                obtained = float(course[2])
                maximum = float(course[3])

                if maximum > 0:
                    percentage = (obtained / maximum) * 100
                    grade = get_grade(percentage)
                else:
                    percentage = 0
                    grade = "N/A"

                total_obtained += obtained
                total_maximum += maximum

                print(f"\nCourse: {course_code} - {course_name}")
                print(f"Marks: {obtained:.2f} / {maximum:.2f}")
                print(f"Percentage: {percentage:.2f}%")
                print(f"Grade: {grade}")

            if total_maximum > 0:
                overall_percentage = (
                    total_obtained / total_maximum
                ) * 100

                overall_grade = get_grade(overall_percentage)

                print("\n-----------------------------------------------------")
                print(f"Overall Marks: {total_obtained:.2f} / {total_maximum:.2f}")
                print(f"Overall Percentage: {overall_percentage:.2f}%")
                print(f"Overall Grade: {overall_grade}")

        attendance_query = """
            SELECT
                COUNT(*) AS total_classes,
                SUM(CASE WHEN status = 'Present' THEN 1 ELSE 0 END)
            FROM attendance
            WHERE student_id = %s
        """

        cursor.execute(attendance_query, (int(student_id),))
        attendance = cursor.fetchone()

        total_classes = attendance[0] or 0
        present_classes = attendance[1] or 0

        print("\n--------------- ATTENDANCE ----------------")

        if total_classes > 0:
            attendance_percentage = (
                present_classes / total_classes
            ) * 100

            print(f"Total Classes: {total_classes}")
            print(f"Present: {present_classes}")
            print(f"Absent: {total_classes - present_classes}")
            print(f"Attendance: {attendance_percentage:.2f}%")

            if attendance_percentage >= 75:
                print("Attendance Status: Eligible")
            else:
                print("Attendance Status: Short Attendance")
        else:
            print("No attendance records found.")

        print("\n========================================")

    except ValueError:
        print("Student ID must be a valid number.")

    except Exception as e:
        print(f"Error generating report: {e}")

    finally:
        cursor.close()
        connection.close()


def reports_menu():
    while True:
        print("\n========================================")
        print("              REPORTS")
        print("========================================")
        print("1. Student Academic Report")
        print("2. Back to Main Menu")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            student_report()

        elif choice == "2":
            break

        else:
            print("Invalid choice. Please try again.")
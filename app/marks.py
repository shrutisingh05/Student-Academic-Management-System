from database import get_connection


def add_marks():
    print("\n========== ADD MARKS ==========")

    try:
        student_id = int(input("Student ID: ").strip())
        assessment_id = int(input("Assessment ID: ").strip())
        marks_obtained = float(input("Marks obtained: ").strip())
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT max_marks FROM assessments WHERE assessment_id = %s",
            (assessment_id,)
        )
        assessment = cursor.fetchone()

        if not assessment:
            print("Assessment not found.")
            return

        max_marks = float(assessment[0])

        if marks_obtained < 0:
            print("Marks cannot be negative.")
            return

        if marks_obtained > max_marks:
            print(f"Marks cannot exceed maximum marks ({max_marks}).")
            return

        cursor.execute(
             """
             SELECT student_id
             FROM marks
             WHERE student_id = %s
             AND assessment_id = %s
             """,
            (student_id, assessment_id)
             )

        if cursor.fetchone():
           print("Marks already exist for this student and assessment.")
           print("Use a different assessment or student.")
           return

        cursor.execute(
            """
            INSERT INTO marks
            (student_id, assessment_id, marks_obtained)
            VALUES (%s, %s, %s)
            """,
            (student_id, assessment_id, marks_obtained)
        )

        connection.commit()
        print("Marks added successfully.")

    except Exception as e:
        connection.rollback()
        print(f"Error adding marks: {e}")

    finally:
        cursor.close()
        connection.close()


def view_marks():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                s.roll_number,
                CONCAT(s.first_name, ' ', COALESCE(s.last_name, '')),
                c.course_code,
                a.assessment_name,
                a.max_marks,
                m.marks_obtained
            FROM marks m
            JOIN students s ON m.student_id = s.student_id
            JOIN assessments a ON m.assessment_id = a.assessment_id
            JOIN courses c ON a.course_id = c.course_id
            ORDER BY s.student_id
        """

        cursor.execute(query)
        marks = cursor.fetchall()

        if not marks:
            print("\nNo marks found.")
            return

        print("\n================ MARKS ================")

        for mark in marks:
            print(f"Student: {mark[0]} - {mark[1]}")
            print(f"Course: {mark[2]}")
            print(f"Assessment: {mark[3]}")
            print(f"Marks: {mark[5]} / {mark[4]}")
            print("---------------------------------------")

    except Exception as e:
        print(f"Error fetching marks: {e}")

    finally:
        cursor.close()
        connection.close()


def marks_menu():
    while True:
        print("\n========================================")
        print("            MARKS MANAGEMENT")
        print("========================================")
        print("1. Add Marks")
        print("2. View Marks")
        print("3. Back to Main Menu")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_marks()
        elif choice == "2":
            view_marks()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")
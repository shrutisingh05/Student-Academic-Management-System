from database import get_connection

def add_assessment():
    print("\n========== ADD ASSESSMENT ==========")

    try:
        course_id = int(input("Course ID: ").strip())
        maximum_marks = float(input("Maximum marks: ").strip())
    except ValueError:
        print("Course ID must be a valid number and maximum marks must be numeric.")
        return

    assessment_name = input("Assessment name: ").strip()
    assessment_type = input("Assessment type: ").strip()
    assessment_date = input("Assessment date (YYYY-MM-DD): ").strip()

    if not assessment_name:
        print("Assessment name cannot be empty.")
        return

    if not assessment_type:
        print("Assessment type cannot be empty.")
        return

    if maximum_marks <= 0:
        print("Maximum marks must be greater than 0.")
        return

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT course_id FROM courses WHERE course_id = %s",
            (course_id,)
        )

        if not cursor.fetchone():
            print("Course not found.")
            return

        cursor.execute(
            """
            SELECT assessment_id
            FROM assessments
            WHERE course_id = %s
            AND assessment_name = %s
            """,
            (course_id, assessment_name)
        )

        if cursor.fetchone():
            print("An assessment with this name already exists for this course.")
            return

        cursor.execute(
            """
            INSERT INTO assessments
            (course_id, assessment_name, assessment_type,
             assessment_date, max_marks)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                course_id,
                assessment_name,
                assessment_type,
                assessment_date,
                maximum_marks
            )
        )

        connection.commit()
        print("Assessment added successfully.")

    except Exception as e:
        connection.rollback()
        print(f"Error adding assessment: {e}")

    finally:
        cursor.close()
        connection.close()


def view_assessments():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                a.assessment_id,
                c.course_code,
                c.course_name,
                a.assessment_name,
                a.assessment_type,
                a.assessment_date,
                a.max_marks
            FROM assessments a
            JOIN courses c ON a.course_id = c.course_id
            ORDER BY a.assessment_id
        """

        cursor.execute(query)
        assessments = cursor.fetchall()

        if not assessments:
            print("\nNo assessments found.")
            return

        print("\n================ ASSESSMENTS ================")

        for a in assessments:
            print(f"ID: {a[0]}")
            print(f"Course: {a[1]} - {a[2]}")
            print(f"Name: {a[3]}")
            print(f"Type: {a[4]}")
            print(f"Date: {a[5]}")
            print(f"Maximum Marks: {a[6]}")
            print("---------------------------------------------")

    except Exception as e:
        print(f"Error fetching assessments: {e}")

    finally:
        cursor.close()
        connection.close()


def assessment_menu():
    while True:
        print("\n========================================")
        print("         ASSESSMENT MANAGEMENT")
        print("========================================")
        print("1. Add Assessment")
        print("2. View Assessments")
        print("3. Back to Main Menu")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_assessment()
        elif choice == "2":
            view_assessments()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")
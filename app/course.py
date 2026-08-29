from database import get_connection


def add_course():
    print("\n========== ADD COURSE ==========")

    code = input("Course code: ").strip()
    name = input("Course name: ").strip()
    credits = input("Credits: ").strip()
    department_id = input("Department ID: ").strip()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO courses
            (course_code, course_name, credits, department_id)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (code, name, int(credits), int(department_id))
        )

        connection.commit()

        print("Course added successfully.")

    except Exception as e:
        connection.rollback()
        print(f"Error adding course: {e}")

    finally:
        cursor.close()
        connection.close()


def view_courses():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                c.course_id,
                c.course_code,
                c.course_name,
                c.credits,
                d.department_code,
                d.department_name
            FROM courses c
            JOIN departments d
                ON c.department_id = d.department_id
            ORDER BY c.course_id
        """

        cursor.execute(query)

        courses = cursor.fetchall()

        if not courses:
            print("\nNo courses found.")
            return

        print("\n================ COURSES ================")

        for course in courses:
            print(f"ID: {course[0]}")
            print(f"Code: {course[1]}")
            print(f"Name: {course[2]}")
            print(f"Credits: {course[3]}")
            print(f"Department: {course[4]} - {course[5]}")
            print("----------------------------------------")

    except Exception as e:
        print(f"Error fetching courses: {e}")

    finally:
        cursor.close()
        connection.close()


def search_course():
    search = input("\nEnter course code or name: ").strip()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            SELECT
                c.course_id,
                c.course_code,
                c.course_name,
                c.credits,
                d.department_name
            FROM courses c
            JOIN departments d
                ON c.department_id = d.department_id
            WHERE c.course_code LIKE %s
               OR c.course_name LIKE %s
        """

        pattern = f"%{search}%"

        cursor.execute(query, (pattern, pattern))

        courses = cursor.fetchall()

        if not courses:
            print("No matching courses found.")
            return

        print("\n============== SEARCH RESULTS ==============")

        for course in courses:
            print(f"ID: {course[0]}")
            print(f"Code: {course[1]}")
            print(f"Name: {course[2]}")
            print(f"Credits: {course[3]}")
            print(f"Department: {course[4]}")
            print("--------------------------------------------")

    except Exception as e:
        print(f"Error searching courses: {e}")

    finally:
        cursor.close()
        connection.close()


def course_menu():
    while True:
        print("\n========================================")
        print("           COURSE MANAGEMENT")
        print("========================================")
        print("1. Add Course")
        print("2. View Courses")
        print("3. Search Course")
        print("4. Back to Main Menu")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_course()

        elif choice == "2":
            view_courses()

        elif choice == "3":
            search_course()

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")
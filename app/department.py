from database import get_connection


def add_department():
    code = input("Enter department code: ").strip()
    name = input("Enter department name: ").strip()

    if not code or not name:
        print("Department code and name are required.")
        return

    connection = get_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO departments (department_code, department_name)
            VALUES (%s, %s)
        """

        cursor.execute(query, (code, name))
        connection.commit()

        print("Department added successfully.")

    except Exception as e:
        connection.rollback()
        print(f"Error adding department: {e}")

    finally:
        cursor.close()
        connection.close()


def view_departments():
    connection = get_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT department_id, department_code, department_name, created_at
            FROM departments
            ORDER BY department_id
        """)

        departments = cursor.fetchall()

        if not departments:
            print("\nNo departments found.")
            return

        print("\n================ DEPARTMENTS ================")

        for department in departments:
            print(f"ID   : {department[0]}")
            print(f"Code : {department[1]}")
            print(f"Name : {department[2]}")
            print(f"Created: {department[3]}")
            print("---------------------------------------------")

    except Exception as e:
        print(f"Error fetching departments: {e}")

    finally:
        cursor.close()
        connection.close()


def department_menu():
    while True:
        print("\n========================================")
        print("       DEPARTMENT MANAGEMENT")
        print("========================================")
        print("1. Add Department")
        print("2. View Departments")
        print("3. Back to Main Menu")
        print("========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_department()

        elif choice == "2":
            view_departments()

        elif choice == "3":
            break

        else:
            print("Invalid choice. Please try again.")
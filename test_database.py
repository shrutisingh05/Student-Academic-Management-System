from app.database import get_connection

connection = get_connection()

if connection.is_connected():
    print("MySQL database connected successfully!")

connection.close()
import mysql.connector as SQLC

def database_connection():
    try:
        connection = SQLC.connect(
            host="localhost",
            user="root",
            password="root",
            database="atm"
        )
        return connection
    except Exception as e:
        return f"Database connection failed: {e}"
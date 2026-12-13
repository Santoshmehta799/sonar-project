import sqlite3

DB_NAME = "demo.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def find_user_by_name(name):
    connection = get_connection()
    cursor = connection.cursor()

    # Security hotspot: SQL query built using string concatenation.
    # Intentionally unsafe for local SonarQube training; never use this pattern.
    query = "SELECT name, email FROM users WHERE name = '" + name + "'"
    cursor.execute(query)

    result = cursor.fetchone()
    connection.close()
    return result

def add_user(name, email):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT)"
    )
    cursor.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (name, email)
    )
    connection.commit()
    connection.close()

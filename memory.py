
import sqlite3


DATABASE_NAME = "evomind.db"


def initialize_database():

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()

    connection.close()

    print("Database initialized successfully.")


def save_message(role, content):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute(
        """INSERT INTO conversations (role, content)VALUES (?, ?)""",
        (role, content)
    )

    connection.commit()

    connection.close()


def load_recent_messages(limit=6):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute(
        """SELECT role, content FROM conversations ORDER BY id DESC LIMIT ?""",
        (limit,)
    )

    rows = cursor.fetchall()

    connection.close()

    rows.reverse()

    messages = [
        {
            "role": row[0],
            "content": row[1]
        }
        for row in rows
    ]

    return messages

def clear_memory():

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("DELETE FROM conversations")

    connection.commit()

    connection.close()

    print("Memory cleared successfully.")

def save_turn(user_message, assistant_message):

    connection = sqlite3.connect(DATABASE_NAME)

    try:

        cursor = connection.cursor()

        cursor.executemany(
            """
            INSERT INTO conversations (role, content)
            VALUES (?, ?)
            """,
            [
                ("user", user_message),
                ("assistant", assistant_message)
            ]
        )

        connection.commit()

    except Exception:

        connection.rollback()

        raise

    finally:

        connection.close()

if __name__ == "__main__":

    initialize_database()

    clear_memory()

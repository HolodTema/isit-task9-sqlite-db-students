import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

# create DB tables
cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY NOT NULL UNIQUE,
        studying_level_id INTEGER NOT NULL,
        studying_direction_id INTEGER NOT NULL,
        studying_type_id INTEGER NOT NULL,
        surname TEXT NOT NULL,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        average_score INTEGER NOT NULL
    );
    CREATE TABLE IF NOT EXISTS studying_levels (
        id INTEGER PRIMARY KEY NOT NULL UNIQUE,
        name TEXT NOT NULL UNIQUE
    );
    CREATE TABLE IF NOT EXISTS studying_directions (
        id INTEGER PRIMARY KEY NOT NULL UNIQUE,
        name TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS studying_types (
        id INTEGER PRIMARY KEY NOT NULL UNIQUE,
        name TEXT NOT NULL
    );
""")

def main():
    pass


if __name__ == "__main__":
    main()



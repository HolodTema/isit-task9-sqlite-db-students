import sqlite3


def main():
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
            average_score INTEGER NOT NULL,
            FOREIGN KEY (studying_level_id) REFERENCES studying_levels(id),
            FOREIGN KEY (studying_direction_id) REFERENCES studying_directions(id),
            FOREIGN KEY (studying_type_id) REFERENCES studying_types(id)
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS studying_levels (
            id INTEGER PRIMARY KEY NOT NULL UNIQUE,
            name TEXT NOT NULL UNIQUE
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS studying_directions (
           id INTEGER PRIMARY KEY NOT NULL UNIQUE,
           name TEXT NOT NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS studying_types (
            id INTEGER PRIMARY KEY NOT NULL UNIQUE,
            name TEXT NOT NULL
        );
    """)
    
    studying_levels = []
    studying_directions = []
    studying_types = []

    with open("./data/studying_levels.txt") as f:
        for level in f:
            id, name = level.split(" ")
            name = name.strip()
            studying_levels += [(id, name)]

    studying_directions = []
    with open("./data/studying_directions.txt") as f:
        for direction in f:
            id, name = direction.split(" ")
            name = name.strip()
            studying_directions += [(id, name)]

    with open("./data/studying_types.txt") as f:
        for studying_type in f:
            id, name = studying_type.split(" ")
            name = name.strip()
            studying_types += [(id, name)]


    cursor.executemany(
        "INSERT OR IGNORE INTO studying_levels (id, name) VALUES (?, ?)",
        studying_levels
    )
    cursor.executemany(
        "INSERT OR IGNORE INTO studying_directions (id, name) VALUES (?, ?)",
        studying_directions
    )

    cursor.executemany(
        "INSERT OR IGNORE INTO studying_types (id, name) VALUES (?, ?)",
        studying_types
    )

    






if __name__ == "__main__":
    main()



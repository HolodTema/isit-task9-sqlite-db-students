import sqlite3


def request_count_students(cursor):
    print("1. Count all the students:")
    cursor.execute("""
        SELECT COUNT(*) FROM students;
    """)
    print(cursor.fetchone())
    print()


def request_count_students_by_direction(cursor):
    print("2. Count students by directions:")
    cursor.execute("""
        SELECT studying_directions.name, COUNT(students.id) FROM students
            INNER JOIN studying_directions ON 
                students.studying_direction_id = studying_directions.id
            GROUP BY students.studying_direction_id;
    """)
    print(cursor.fetchall())
    print()


def request_count_students_by_type(cursor):
    print("3. Count students by types (очно, заочно и тд):")
    cursor.execute("""
        SELECT studying_types.name, COUNT(students.id) FROM students
            INNER JOIN studying_types ON 
                students.studying_type_id = studying_types.id
            GROUP BY students.studying_type_id
    """)
    print(cursor.fetchall())
    print()


def request_max_min_average_score_by_direction(cursor):
    print("4. Max, min, average score of students by directions:")
    cursor.execute("""
        SELECT studying_directions.name, MAX(students.average_score), MIN(students.average_score), AVG(students.average_score) FROM students
            INNER JOIN studying_directions ON 
                students.studying_direction_id = studying_directions.id
            GROUP BY students.studying_direction_id
    """)
    print(cursor.fetchall())
    print()


def request_average_score_by_direction_level_type(cursor):
    print("5. Average score of students by directions, levels, types of studying:")
    cursor.execute("""
        SELECT studying_directions.name, AVG(students.average_score) FROM students
            INNER JOIN studying_directions ON
                students.studying_direction_id = studying_directions.id
            GROUP BY students.studying_direction_id
    """)
    print(cursor.fetchall())
    cursor.execute("""
        SELECT studying_levels.name, AVG(students.average_score) FROM students
            INNER JOIN studying_levels ON
                students.studying_level_id = studying_levels.id
            GROUP BY students.studying_level_id
    """)
    print(cursor.fetchall())
    cursor.execute("""
        SELECT studying_types.name, AVG(students.average_score) FROM students
            INNER JOIN studying_types ON
                students.studying_type_id = studying_types.id
            GROUP BY students.studying_type_id
    """)
    print(cursor.fetchall())
    print()


def request_five_best_students_by_average_score(cursor):
    print("6. Get five the best students of Прикладная информатика, очная форма обучения by their average score:")
    print("Format: id, ФИО, average_score")
    cursor.execute("""
        SELECT students.id, students.surname, students.first_name, students.last_name, students.average_score FROM students
            INNER JOIN studying_directions ON
                students.studying_direction_id = studying_directions.id
            INNER JOIN studying_types ON 
                students.studying_type_id = studying_types.id
            WHERE studying_directions.name = "Прикладная_информатика" AND studying_types.name = "очная"
            ORDER BY students.average_score DESC
            LIMIT 5
    """)
    print(cursor.fetchall())
    print()


def request_how_many_same_surname(cursor):
    print("7. Count how many same-surname students:")
    cursor.execute("""
        SELECT surname, COUNT(*) as count FROM students
        GROUP BY surname
        HAVING count > 1
        ORDER BY count DESC;
    """)
    print(cursor.fetchall())
    print()


def request_how_many_namesakes(cursor):
    print("8. Count how many namesakes students (полные тезки):")
    cursor.execute("""
        SELECT surname, first_name, last_name, COUNT(*) as count FROM students
        GROUP BY surname, first_name, last_name
        HAVING count > 1
        ORDER BY count DESC
    """)
    print(cursor.fetchall())
    print()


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
    students = []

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

    with open("./data/students.txt") as f:
        for student in f:
            # id, level_id, dir_id, type_id, surname, first_name, last_name, average_score = student.split(" ")
            list_student = student.split(" ")
            # surname = surname.strip()
            # first_name = first_name.strip()
            # last_name = last_name.strip()
            list_student[7] = list_student[7].strip()
            students += [tuple(list_student)]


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
    cursor.executemany("""
        INSERT OR IGNORE INTO students (id,
                                        studying_level_id,
                                        studying_direction_id,
                                        studying_type_id,
                                        surname,
                                        first_name,
                                        last_name,
                                        average_score
                                        ) VALUES (
                                        ?, ?, ?, ?, ?, ?, ?, ?
                                        )
        """,
        students
    )
    
    # DB requests
    # 1
    request_count_students(cursor)
    # 2
    request_count_students_by_direction(cursor)
    # 3
    request_count_students_by_type(cursor)
    # 4
    request_max_min_average_score_by_direction(cursor)
    # 5
    request_average_score_by_direction_level_type(cursor)
    # 6
    request_five_best_students_by_average_score(cursor)
    # 7
    request_how_many_same_surname(cursor)
    # 8
    request_how_many_namesakes(cursor)




if __name__ == "__main__":
    main()



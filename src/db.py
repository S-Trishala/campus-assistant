
import os
import sqlite3

DB_PATH = os.path.join("data", "campus.db")

os.makedirs("data", exist_ok=True)


def get_conn():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_conn()
    cur = conn.cursor()

    # Table 1: Rooms
    cur.execute("""
        CREATE TABLE IF NOT EXISTS rooms (
            room_id TEXT PRIMARY KEY,
            building TEXT NOT NULL,
            capacity INTEGER NOT NULL,
            room_type TEXT NOT NULL
        )
    """)

    # Table 2: Timetable
    cur.execute("""
        CREATE TABLE IF NOT EXISTS timetable (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            day TEXT NOT NULL,
            slot TEXT NOT NULL,
            course_code TEXT NOT NULL,
            faculty TEXT NOT NULL,
            section TEXT NOT NULL,
            room_id TEXT NOT NULL
        )
    """)

    # Table 3: Absences
    cur.execute("""
        CREATE TABLE IF NOT EXISTS absences (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            day TEXT NOT NULL,
            slot TEXT NOT NULL,
            faculty TEXT NOT NULL,
            course_code TEXT NOT NULL,
            reason TEXT,
            reported_by TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS room_bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            day TEXT NOT NULL,
            slot TEXT NOT NULL,
            room_id TEXT NOT NULL,
            section TEXT NOT NULL,
            booked_by TEXT NOT NULL,
            UNIQUE(day, slot, room_id)
        )
    """)
    conn.commit()
    conn.close()


# Synthetic SIT Dataset

ROOMS = [
    ("LH-101", "Academic Block A", 60, "lecture"),
    ("LH-102", "Academic Block A", 60, "lecture"),
    ("LH-201", "Academic Block B", 45, "lecture"),
    ("LH-202", "Academic Block B", 45, "lecture"),
    ("CCE-LAB-1", "CCE Block", 30, "lab"),
    ("CCE-LAB-2", "CCE Block", 30, "lab"),
]

TIMETABLE = [
    ("Monday", "09:00-10:00", "CCE-201", "Dr. Rao", "CCE-A", "LH-101"),
    ("Monday", "09:00-10:00", "CCE-202", "Prof. Mehta", "CCE-B", "LH-102"),
    ("Monday", "10:00-11:00", "CCE-203", "Dr. Iyer", "CCE-A", "LH-101"),
    ("Monday", "10:00-11:00", "CCE-205L", "Prof. Nair", "CCE-B", "CCE-LAB-1"),
    ("Monday", "11:15-12:15", "CCE-204", "Dr. Sharma", "CCE-A", "LH-201"),
    ("Tuesday", "09:00-10:00", "CCE-201", "Dr. Rao", "CCE-B", "LH-102"),
    ("Tuesday", "10:00-11:00", "CCE-208", "Dr. Iyer", "CCE-A", "LH-201"),
    ("Tuesday", "10:00-11:00", "CCE-210L", "Prof. Nair", "CCE-A", "CCE-LAB-2"),
    ("Wednesday", "09:00-10:00", "CCE-202", "Prof. Mehta", "CCE-A", "LH-101"),
    ("Wednesday", "11:15-12:15", "CCE-206", "Dr. Sharma", "CCE-B", "LH-202"),
    ("Thursday", "09:00-10:00", "CCE-203", "Dr. Iyer", "CCE-B", "LH-102"),
    ("Friday", "10:00-11:00", "CCE-201", "Dr. Rao", "CCE-A", "LH-101"),
]


def seed_db():
    conn = get_conn()
    cur = conn.cursor()

    count = cur.execute(
        "SELECT COUNT(*) FROM rooms"
    ).fetchone()[0]

    if count == 0:

        cur.executemany(
            "INSERT INTO rooms VALUES (?, ?, ?, ?)",
            ROOMS
        )

        cur.executemany(
            """INSERT INTO timetable
            (day, slot, course_code, faculty, section, room_id)
            VALUES (?, ?, ?, ?, ?, ?)""",
            TIMETABLE
        )

        conn.commit()
        print("Seeded rooms and timetable!")

    else:
        print("Database already seeded.")

    conn.close()


if __name__ == "__main__":
    init_db()
    seed_db()

    conn = get_conn()
    cur = conn.cursor()

    room_count = cur.execute(
        "SELECT COUNT(*) FROM rooms"
    ).fetchone()[0]

    timetable_count = cur.execute(
        "SELECT COUNT(*) FROM timetable"
    ).fetchone()[0]

    print("Database initialized at", DB_PATH)
    print("Total rooms:", room_count)
    print("Total timetable entries:", timetable_count)

    conn.close()

import sqlite3
from src.db import get_conn

def get_timetable(day: str, section: str) -> list[dict]:
    conn = get_conn()
    conn.row_factory = sqlite3.Row  # lets us convert rows directly to dicts!
    cur = conn.cursor()

    cur.execute("""
        SELECT t.slot, t.course_code, t.faculty, t.room_id, r.building, r.capacity
        FROM timetable t
        JOIN rooms r ON t.room_id = r.room_id
        WHERE LOWER(t.day) = LOWER(?) AND UPPER(t.section) = UPPER(?)
        ORDER BY t.slot
    """, (day, section))

    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]
def find_free_rooms(day: str, slot: str, min_capacity: int = 0) -> list[dict]:
    conn = get_conn()
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute("""
        SELECT
            rooms.room_id,
            rooms.building,
            rooms.capacity,
            rooms.room_type
        FROM rooms
        LEFT JOIN timetable
        ON rooms.room_id = timetable.room_id
        AND timetable.day = ?
        AND timetable.slot = ?
        WHERE timetable.room_id IS NULL
        AND rooms.capacity >= ?
    """, (day, slot, min_capacity))

    rows = cur.fetchall()

    conn.close()

    return [dict(r) for r in rows]

def report_absence(day: str, slot: str, faculty: str, course_code: str, reason: str, reported_by: str) -> dict:

    conn = get_conn()
    cur = conn.cursor()

    # 1. Prevent duplicate entries
    existing = cur.execute(
        "SELECT id FROM absences WHERE LOWER(day) = LOWER(?) AND slot = ? AND LOWER(faculty) = LOWER(?)",
        (day, slot, faculty)
    ).fetchone()

    if existing is not None:
        conn.close()
        return {
            "status": "already_reported",
            "faculty": faculty,
            "day": day,
            "slot": slot
        }

    # 2. Insert the absence
    cur.execute(
        """INSERT INTO absences
        (day, slot, faculty, course_code, reason, reported_by)
        VALUES (?, ?, ?, ?, ?, ?)""",
        (day, slot, faculty, course_code, reason, reported_by)
    )

    conn.commit()
    conn.close()

    return {
        "status": "recorded",
        "faculty": faculty,
        "day": day,
        "slot": slot
    }


if __name__ == "__main__":
    print(report_absence("Monday", "09:00-10:00", "Dr. Rao", "CCE-201", "Medical leave", "CR_101"))
    print(report_absence("Monday", "09:00-10:00", "Dr. Rao", "CCE-201", "Medical leave", "CR_101"))
import sqlite3
from src.db import get_conn
import difflib
VALID_DAYS = {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday"}
VALID_SLOTS = {"09:00-10:00", "10:00-11:00", "11:15-12:15", "02:00-03:00"}
VALID_SECTIONS = {"CCE-A", "CCE-B"}
def get_timetable(day: str, section: str) -> list[dict]:
    if day.strip().capitalize() not in VALID_DAYS:
        raise ValueError(f"Invalid day: {day}. Valid days: {VALID_DAYS}")
    if section.strip().upper() not in VALID_SECTIONS:
        raise ValueError(
            f"Invalid section: {section}. Valid sections: {VALID_SECTIONS}"
        )

    day = day.strip().capitalize()
    section = section.strip().upper()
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

def match_faculty(name: str) -> str:

    conn = get_conn()
    cur = conn.cursor()

    rows = cur.execute(
        "SELECT DISTINCT faculty FROM timetable"
    ).fetchall()

    known = [r[0] for r in rows]

    conn.close()

    # 1. Case-insensitive exact or partial match
    for real_name in known:
        if name.strip().lower() in real_name.lower():
            return real_name

    # 2. Fuzzy typo match
    def clean_name(s: str) -> str:
        for prefix in ("prof.", "prof", "dr.", "dr"):
            s = s.lower().replace(prefix, "")
        return s.strip()

    clean_map = {clean_name(r): r for r in known}
    matches = difflib.get_close_matches(clean_name(name), clean_map.keys(), n=1, cutoff=0.7)
    if matches:
        return clean_map[matches[0]]
    raise ValueError(
        f"Unknown faculty '{name}'. Valid options: {known}"
    )



def find_free_rooms(day: str, slot: str, min_capacity: int = 0) -> list[dict]:

    if day.strip().capitalize() not in VALID_DAYS:
        raise ValueError(f"Invalid day: {day}")

    if slot.strip() not in VALID_SLOTS:
        raise ValueError(f"Invalid slot: {slot}")

    day = day.strip().capitalize()
    slot = slot.strip()

    conn = get_conn()
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute("""
        SELECT r.room_id, r.building, r.capacity, r.room_type
        FROM rooms r
        LEFT JOIN timetable t
        ON r.room_id = t.room_id
        AND LOWER(t.day) = LOWER(?)
        AND t.slot = ?
        LEFT JOIN absences a
        ON LOWER(t.day) = LOWER(a.day)
        AND t.slot = a.slot
        AND LOWER(t.faculty) = LOWER(a.faculty)
        WHERE (t.room_id IS NULL OR a.id IS NOT NULL)
        AND r.capacity >= ?
        ORDER BY r.capacity DESC
    """, (day, slot, min_capacity))

    rows = cur.fetchall()

    free_rooms = [dict(r) for r in rows]

    # Verify room IDs
    valid_rows = cur.execute(
        "SELECT room_id FROM rooms"
    ).fetchall()

    valid_rooms = [r[0] for r in valid_rows]

    conn.close()

    for room in free_rooms:
        if room["room_id"] not in valid_rooms:
            raise ValueError(
                f"Invalid room ID: {room['room_id']}"
            )

    return free_rooms



def report_absence(day: str, slot: str, faculty: str, course_code: str, reason: str, reported_by: str) -> dict:

    if day.strip().capitalize() not in VALID_DAYS:
        raise ValueError(f"Invalid day: {day}")

    if slot.strip() not in VALID_SLOTS:
        raise ValueError(f"Invalid slot: {slot}")

    day = day.strip().capitalize()
    slot = slot.strip()

    # Normalize faculty name
    faculty = match_faculty(faculty)

    conn = get_conn()
    cur = conn.cursor()

    # 1. Prevent duplicate entries
    existing = cur.execute(
        """SELECT id FROM absences
        WHERE LOWER(day) = LOWER(?)
        AND slot = ?
        AND LOWER(faculty) = LOWER(?)""",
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
    print("Fuzzy match 'Prof Metha':", match_faculty("Prof Metha"))
    print("Fuzzy match 'rao':", match_faculty("rao"))
    try:
        match_faculty("Prof. Ghost")
    except ValueError as e:
        print("Blocked fake faculty:", e)
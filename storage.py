"""JSON file handling for permanent student and attendance storage."""
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent
STUDENTS_FILE = DATA_DIR / "students.json"
ATTENDANCE_FILE = DATA_DIR / "attendance.json"


def _load(path):
    try:
        if not path.exists():
            return []
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def _save(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = path.with_suffix(path.suffix + ".tmp")
    with temp_path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)
    temp_path.replace(path)


def load_students():
    return _load(STUDENTS_FILE)


def save_students(records):
    _save(STUDENTS_FILE, records)


def load_attendance():
    return _load(ATTENDANCE_FILE)


def save_attendance(records):
    _save(ATTENDANCE_FILE, records)

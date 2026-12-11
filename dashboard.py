"""Dashboard calculations kept separate from the Tkinter interface."""
from attendance import AttendanceManager

def dashboard_data(students, attendance_records, date):
    counts = AttendanceManager(attendance_records).dashboard_counts(date)
    total_students = len(students)
    today_total = sum(counts.values())
    overall = ((today_total - counts["absent"]) / today_total * 100) if today_total else 0
    return {
        "total_students": total_students,
        "present": counts["present"],
        "absent": counts["absent"],
        "late": counts["late"],
        "percentage": overall,
    }

"""Small report helpers."""
from attendance import AttendanceManager

def make_student_report(attendance_records, student_id):
    return AttendanceManager(attendance_records).student_report(student_id)

def low_attendance_students(students, attendance_records, threshold=75):
    manager = AttendanceManager(attendance_records)
    low = []
    for student in students:
        report = manager.student_report(student["student_id"])
        if report["total"] and report["percentage"] < threshold:
            low.append((student, report))
    return low

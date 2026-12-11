"""Attendance marking, queue processing, and report calculations."""
from data_structures import AttendanceQueue

VALID_STATUSES = {"Present", "Absent", "Late"}

class AttendanceManager:
    def __init__(self, records=None):
        self.records = list(records or [])

    def mark(self, student_id, date, status):
        if status not in VALID_STATUSES:
            raise ValueError("Choose Present, Absent or Late.")
        if any(r["student_id"] == student_id and r["date"] == date for r in self.records):
            raise ValueError("Attendance already exists for this student on this date.")
        self.records.append({"student_id": student_id, "date": date, "status": status})

    def update(self, student_id, date, status):
        if status not in VALID_STATUSES:
            raise ValueError("Invalid attendance status.")
        for record in self.records:
            if record["student_id"] == student_id and record["date"] == date:
                record["status"] = status
                return
        raise ValueError("Attendance record not found.")

    def daily(self, date):
        return [r for r in self.records if r["date"] == date]

    def student_report(self, student_id):
        records = [r for r in self.records if r["student_id"] == student_id]
        present = sum(r["status"] == "Present" for r in records)
        late = sum(r["status"] == "Late" for r in records)
        absent = sum(r["status"] == "Absent" for r in records)
        total = len(records)
        percentage = ((present + late) / total * 100) if total else 0
        return {"total": total, "present": present, "late": late,
                "absent": absent, "percentage": percentage}

    def process_queue(self, queue):
        """Move queued attendance records into permanent in-memory records."""
        processed = []
        while not queue.is_empty():
            item = queue.dequeue()
            self.mark(item["student_id"], item["date"], item["status"])
            processed.append(item)
        return processed

    def dashboard_counts(self, date):
        today = self.daily(date)
        return {
            "present": sum(r["status"] == "Present" for r in today),
            "absent": sum(r["status"] == "Absent" for r in today),
            "late": sum(r["status"] == "Late" for r in today),
        }

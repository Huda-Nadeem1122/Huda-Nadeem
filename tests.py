"""Run with: python tests.py"""
import tempfile
from pathlib import Path
from data_structures import AttendanceQueue, UndoStack, linear_search, bubble_sort, StudentLinkedList
from student import StudentManager
from attendance import AttendanceManager
from storage import _save, _load

def sample(sid="S001", roll="01", name="Ayesha"):
    return {"student_id": sid, "roll_no": roll, "name": name,
            "class_name": "BS AI", "semester": "3", "department": "AI"}

def run_tests():
    manager = StudentManager()
    manager.add(sample())
    manager.add(sample("S002", "02", "Zara"))
    assert manager.search("01")["student_id"] == "S001"
    assert manager.search("S002")["name"] == "Zara"
    assert [s["name"] for s in manager.sorted_students("name")] == ["Ayesha", "Zara"]
    linked = StudentLinkedList()
    for s in manager.students: linked.append(s)
    assert len(linked.to_list()) == 2
    manager.update("S001", sample("S001", "01", "Ayesha Khan"))
    assert manager.students[0]["name"] == "Ayesha Khan"
    manager.delete("S002")
    assert len(manager.students) == 1

    attendance = AttendanceManager()
    attendance.mark("S001", "2026-12-06", "Present")
    try:
        attendance.mark("S001", "2026-12-06", "Absent")
        raise AssertionError("Duplicate attendance was not blocked")
    except ValueError:
        pass
    attendance.mark("S001", "2026-12-07", "Absent")
    report = attendance.student_report("S001")
    assert report["present"] == 1 and report["absent"] == 1
    assert report["percentage"] == 50.0
    attendance.update("S001", "2026-12-07", "Late")
    assert attendance.student_report("S001")["late"] == 1

    queue = AttendanceQueue()
    queue.enqueue({"student_id": "S001", "date": "2026-12-08", "status": "Present"})
    attendance.process_queue(queue)
    assert queue.is_empty()
    stack = UndoStack()
    stack.push({"value": 1})
    assert stack.pop() == {"value": 1}
    assert stack.pop() is None

    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "data.json"
        _save(path, manager.students)
        assert _load(path) == manager.students
    print("All project tests passed successfully.")

if __name__ == "__main__":
    run_tests()

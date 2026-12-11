"""Student management operations."""
from data_structures import linear_search, bubble_sort, StudentLinkedList

class StudentManager:
    def __init__(self, students=None):
        self.students = list(students or [])

    def validate(self, student, exclude_id=None):
        required = ["student_id", "roll_no", "name", "class_name", "semester", "department"]
        if any(not str(student.get(k, "")).strip() for k in required):
            raise ValueError("Please fill in all student fields.")
        for existing in self.students:
            if existing["student_id"] == student["student_id"] and existing["student_id"] != exclude_id:
                raise ValueError("Student ID already exists.")
            if existing["roll_no"] == student["roll_no"] and existing["student_id"] != exclude_id:
                raise ValueError("Roll number already exists.")

    def add(self, student):
        self.validate(student)
        self.students.append(dict(student))

    def update(self, student_id, updated):
        self.validate(updated, exclude_id=student_id)
        for index, student in enumerate(self.students):
            if student["student_id"] == student_id:
                self.students[index] = dict(updated)
                return
        raise ValueError("Student not found.")

    def delete(self, student_id):
        for index, student in enumerate(self.students):
            if student["student_id"] == student_id:
                return self.students.pop(index)
        raise ValueError("Student not found.")

    def search(self, query):
        return (linear_search(self.students, "student_id", query)
                or linear_search(self.students, "roll_no", query))

    def sorted_students(self, field):
        return bubble_sort(self.students, field)

    def linked_list_view(self):
        linked = StudentLinkedList()
        for student in self.students:
            linked.append(student)
        return linked.to_list()

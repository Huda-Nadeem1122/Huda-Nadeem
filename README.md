# Student Attendance Management System

A beginner-friendly Python + Tkinter Data Structures Lab project. It uses JSON files for permanent storage and does not use AI or machine learning.

## Features
- Dashboard with total students and today's present, absent, late, and attendance rate.
- Add, view, update, delete, search, and sort students.
- Mark and update daily attendance with duplicate prevention.
- Individual attendance reports and low-attendance warnings (below 75%).
- Undo the last saved change.
- Sample students and attendance are included.

## Data Structures and Algorithms
1. **List / Array:** `StudentManager.students` stores student dictionaries.
2. **Singly Linked List:** `StudentLinkedList` in `data_structures.py`; the Students page builds and traverses it.
3. **Queue (FIFO):** `AttendanceQueue`; attendance entries are processed in arrival order.
4. **Stack (LIFO):** `UndoStack`; the last saved state is restored first.
5. **Linear Search:** `linear_search()` searches student ID or roll number.
6. **Bubble Sort:** `bubble_sort()` sorts by name or roll number.

These are intentionally the most important, easy-to-explain concepts for a university lab demonstration.

## Requirements
- Python 3.9 or newer recommended.
- Tkinter (usually included with Python).
- No third-party packages are needed.

## Run in VS Code
1. Extract `Student_Attendance_Management.zip`.
2. Open the extracted `Student_Attendance_Management` folder in VS Code.
3. Open Terminal → New Terminal.
4. Check Python: `python --version`
5. Run tests: `python tests.py`
6. Start the application: `python main.py`

On some systems, use `py main.py` instead of `python main.py`.

## How to demonstrate
1. Open Students and add a new student.
2. Search by Student ID or Roll Number.
3. Sort students by name.
4. Open Attendance, select a student and date, then mark Present/Absent/Late.
5. Try marking the same student twice on the same date to show duplicate prevention.
6. Open Reports and generate an individual report.
7. Make a change and press Undo Last Action.
8. Close and reopen the app to demonstrate JSON persistence.

## Data files
- `students.json`: permanent student data.
- `attendance.json`: permanent attendance data.

The app saves data after each successful change. Keep these JSON files with the Python files. A backup copy before major edits is recommended.

## Attendance percentage
The project counts Present + Late as attended:
`(Present Days + Late Days) / Total Attendance Records * 100`

This policy is simple and is stated in the report so it can be explained during presentation.

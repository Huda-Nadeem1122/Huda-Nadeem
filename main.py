import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import copy

from student import StudentManager
from attendance import AttendanceManager
from data_structures import AttendanceQueue, UndoStack
from storage import load_students, save_students, load_attendance, save_attendance
from dashboard import dashboard_data
from reports import low_attendance_students

BG = "#F3F6FB"
NAVY = "#172554"
BLUE = "#2563EB"
WHITE = "#FFFFFF"
TEXT = "#1E293B"
MUTED = "#64748B"


class AttendanceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Attendance Management System")
        self.root.geometry("1180x740")
        self.root.minsize(980, 650)
        self.root.configure(bg=BG)

        self.students = StudentManager(load_students())
        self.attendance = AttendanceManager(load_attendance())
        self.undo_stack = UndoStack()
        self.attendance_queue = AttendanceQueue()
        self.current_page = None

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", rowheight=29, font=("Segoe UI", 10),
                             background=WHITE, fieldbackground=WHITE, foreground=TEXT)
        self.style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"),
                             background="#E2E8F0", foreground=NAVY)
        self.style.map("Treeview", background=[("selected", "#DBEAFE")],
                       foreground=[("selected", TEXT)])
        self.style.configure("TCombobox", padding=6)

        self.build_shell()
        self.show_dashboard()

    def snapshot(self):
        return {"students": copy.deepcopy(self.students.students),
                "attendance": copy.deepcopy(self.attendance.records)}

    def save_state(self):
        save_students(self.students.students)
        save_attendance(self.attendance.records)

    def before_change(self):
        self.undo_stack.push(self.snapshot())

    def undo(self):
        old = self.undo_stack.pop()
        if old is None:
            messagebox.showinfo("Undo", "There are no actions to undo.")
            return
        self.students = StudentManager(old["students"])
        self.attendance = AttendanceManager(old["attendance"])
        self.save_state()
        self.refresh_page()
        messagebox.showinfo("Undo", "The previous action has been restored.")

    def build_shell(self):
        sidebar = tk.Frame(self.root, bg=NAVY, width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="STUDENT\nATTENDANCE", bg=NAVY, fg=WHITE,
                 font=("Segoe UI", 17, "bold"), justify="left").pack(anchor="w", padx=22, pady=(28, 35))
        nav_items = [
            ("Dashboard", self.show_dashboard),
            ("Students", self.show_students),
            ("Attendance", self.show_attendance),
            ("Reports", self.show_reports),
        ]
        for label, command in nav_items:
            tk.Button(sidebar, text="  " + label, command=command, anchor="w",
                      bg=NAVY, fg="#E2E8F0", activebackground="#263B70",
                      activeforeground=WHITE, relief="flat", bd=0,
                      font=("Segoe UI", 11), padx=18, pady=13, cursor="hand2").pack(fill="x", padx=10, pady=3)
        tk.Frame(sidebar, bg="#334155", height=1).pack(fill="x", padx=18, pady=20)
        tk.Button(sidebar, text="↶  Undo Last Action", command=self.undo,
                  bg="#263B70", fg=WHITE, activebackground="#36518D",
                  relief="flat", font=("Segoe UI", 10, "bold"),
                  padx=12, pady=11, cursor="hand2").pack(fill="x", padx=12)
        tk.Label(sidebar, text="Data Structures Lab Project", bg=NAVY,
                 fg="#94A3B8", font=("Segoe UI", 8)).pack(side="bottom", pady=18)

        self.content = tk.Frame(self.root, bg=BG)
        self.content.pack(side="left", fill="both", expand=True)
        self.header = tk.Frame(self.content, bg=WHITE, height=65)
        self.header.pack(fill="x")
        self.header.pack_propagate(False)
        self.page_title = tk.Label(self.header, text="Dashboard", bg=WHITE, fg=NAVY,
                                   font=("Segoe UI", 17, "bold"))
        self.page_title.pack(side="left", padx=28, pady=16)
        tk.Label(self.header, text=date.today().isoformat(), bg=WHITE, fg=MUTED,
                 font=("Segoe UI", 10)).pack(side="right", padx=28)
        self.body = tk.Frame(self.content, bg=BG)
        self.body.pack(fill="both", expand=True, padx=26, pady=22)

    def clear_body(self, title):
        for widget in self.body.winfo_children():
            widget.destroy()
        self.page_title.config(text=title)
        self.current_page = title

    def refresh_page(self):
        if self.current_page == "Students":
            self.show_students()
        elif self.current_page == "Attendance":
            self.show_attendance()
        elif self.current_page == "Reports":
            self.show_reports()
        else:
            self.show_dashboard()

    def card(self, parent, title, value, color):
        frame = tk.Frame(parent, bg=WHITE, highlightbackground="#E2E8F0", highlightthickness=1)
        tk.Label(frame, text=title, bg=WHITE, fg=MUTED, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=16, pady=(14, 4))
        tk.Label(frame, text=str(value), bg=WHITE, fg=color, font=("Segoe UI", 23, "bold")).pack(anchor="w", padx=16, pady=(0, 14))
        return frame

    def show_dashboard(self):
        self.clear_body("Dashboard")
        data = dashboard_data(self.students.students, self.attendance.records, date.today().isoformat())
        tk.Label(self.body, text="Attendance overview for today", bg=BG, fg=MUTED,
                 font=("Segoe UI", 11)).pack(anchor="w", pady=(0, 16))
        cards = tk.Frame(self.body, bg=BG)
        cards.pack(fill="x")
        values = [
            ("Total Students", data["total_students"], BLUE),
            ("Present Today", data["present"], "#059669"),
            ("Absent Today", data["absent"], "#DC2626"),
            ("Late Today", data["late"], "#D97706"),
            ("Attendance Rate", f'{data["percentage"]:.1f}%', "#7C3AED"),
        ]
        for i, item in enumerate(values):
            c = self.card(cards, *item)
            c.grid(row=0, column=i, sticky="nsew", padx=5)
            cards.grid_columnconfigure(i, weight=1)
        panel = tk.Frame(self.body, bg=WHITE, highlightbackground="#E2E8F0", highlightthickness=1)
        panel.pack(fill="both", expand=True, pady=22)
        tk.Label(panel, text="Quick Guide", bg=WHITE, fg=NAVY,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=20, pady=(20, 10))
        guide = ("1. Add students from the Students page.\n"
                 "2. Select a date and mark Present, Absent or Late in Attendance.\n"
                 "3. Use Reports to view student percentages and low attendance warnings.\n"
                 "4. Use Undo Last Action to restore the previous saved state.")
        tk.Label(panel, text=guide, bg=WHITE, fg=TEXT, justify="left",
                 font=("Segoe UI", 11), lineheight=25).pack(anchor="w", padx=20, pady=5)
        tk.Label(panel, text="Note: Dashboard counts are for today's date.",
                 bg=WHITE, fg=MUTED, font=("Segoe UI", 9, "italic")).pack(anchor="w", padx=20, pady=15)

    def make_table(self, parent, columns, headings, height=11):
        wrap = tk.Frame(parent, bg=WHITE)
        wrap.pack(fill="both", expand=True, pady=10)
        tree = ttk.Treeview(wrap, columns=columns, show="headings", height=height)
        for col, heading in zip(columns, headings):
            tree.heading(col, text=heading)
            tree.column(col, width=130, anchor="center")
        scroll = ttk.Scrollbar(wrap, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        return tree

    def show_students(self):
        self.clear_body("Student Management")
        form = tk.Frame(self.body, bg=WHITE, padx=15, pady=12,
                        highlightbackground="#E2E8F0", highlightthickness=1)
        form.pack(fill="x")
        fields = [
            ("Student ID", "student_id"), ("Roll Number", "roll_no"),
            ("Student Name", "name"), ("Class", "class_name"),
            ("Semester", "semester"), ("Department", "department")
        ]
        self.student_vars = {}
        for i, (label, key) in enumerate(fields):
            r, c = divmod(i, 3)
            cell = tk.Frame(form, bg=WHITE)
            cell.grid(row=r, column=c, sticky="ew", padx=8, pady=5)
            tk.Label(cell, text=label, bg=WHITE, fg=MUTED,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w")
            var = tk.StringVar()
            self.student_vars[key] = var
            tk.Entry(cell, textvariable=var, relief="solid", bd=1,
                     font=("Segoe UI", 10)).pack(fill="x", ipady=6)
            form.grid_columnconfigure(c, weight=1)

        actions = tk.Frame(form, bg=WHITE)
        actions.grid(row=2, column=0, columnspan=3, sticky="w", padx=8, pady=(8, 2))
        self.action_button(actions, "Add Student", self.add_student)
        self.action_button(actions, "Update Selected", self.update_student, "#0F766E")
        self.action_button(actions, "Delete Selected", self.delete_student, "#DC2626")
        self.action_button(actions, "Clear", self.clear_student_form, "#64748B")

        tools = tk.Frame(self.body, bg=BG)
        tools.pack(fill="x", pady=(14, 2))
        self.student_search = tk.StringVar()
        tk.Entry(tools, textvariable=self.student_search, width=28,
                 font=("Segoe UI", 10), relief="solid", bd=1).pack(side="left", ipady=6)
        self.action_button(tools, "Search ID / Roll No.", self.search_student)
        self.action_button(tools, "Sort by Name", lambda: self.populate_students(self.students.sorted_students("name")), "#475569")
        self.action_button(tools, "Sort by Roll No.", lambda: self.populate_students(self.students.sorted_students("roll_no")), "#475569")

        self.student_tree = self.make_table(self.body,
            ("student_id", "roll_no", "name", "class_name", "semester", "department"),
            ("Student ID", "Roll No.", "Name", "Class", "Semester", "Department"))
        self.student_tree.bind("<<TreeviewSelect>>", self.select_student)
        self.populate_students(self.students.students)

    def action_button(self, parent, text, command, color=BLUE):
        tk.Button(parent, text=text, command=command, bg=color, fg=WHITE,
                  activebackground=color, activeforeground=WHITE, relief="flat",
                  padx=12, pady=8, font=("Segoe UI", 9, "bold"),
                  cursor="hand2").pack(side="left", padx=(0, 7))

    def populate_students(self, records):
        self.student_tree.delete(*self.student_tree.get_children())
        # Build and traverse a linked list for the records currently being displayed.
        from data_structures import StudentLinkedList
        linked = StudentLinkedList()
        for record in records:
            linked.append(record)
        linked_records = linked.to_list()
        for s in linked_records:
            self.student_tree.insert("", "end", values=tuple(s.get(k, "") for k in
                ("student_id", "roll_no", "name", "class_name", "semester", "department")))

    def clear_student_form(self):
        for var in self.student_vars.values():
            var.set("")
        for item in self.student_tree.selection():
            self.student_tree.selection_remove(item)

    def get_student_form(self):
        return {key: var.get().strip() for key, var in self.student_vars.items()}

    def add_student(self):
        student = self.get_student_form()
        try:
            self.students.validate(student)
            self.before_change()
            self.students.add(student)
            self.save_state()
            self.populate_students(self.students.students)
            self.clear_student_form()
            messagebox.showinfo("Success", "Student added successfully.")
        except ValueError as exc:
            messagebox.showerror("Invalid Input", str(exc))

    def select_student(self, _event=None):
        selected = self.student_tree.selection()
        if not selected:
            return
        values = self.student_tree.item(selected[0], "values")
        for key, value in zip(self.student_vars, values):
            self.student_vars[key].set(value)

    def update_student(self):
        selected = self.student_tree.selection()
        if not selected:
            messagebox.showwarning("Select Student", "Select a student from the table first.")
            return
        old_id = self.student_tree.item(selected[0], "values")[0]
        updated = self.get_student_form()
        try:
            self.before_change()
            self.students.update(old_id, updated)
            self.save_state()
            self.populate_students(self.students.students)
            self.clear_student_form()
            messagebox.showinfo("Success", "Student updated successfully.")
        except ValueError as exc:
            self.undo_stack.pop()
            messagebox.showerror("Error", str(exc))

    def delete_student(self):
        selected = self.student_tree.selection()
        if not selected:
            messagebox.showwarning("Select Student", "Select a student first.")
            return
        student_id = self.student_tree.item(selected[0], "values")[0]
        if not messagebox.askyesno("Confirm Delete", "Delete this student and their attendance records?"):
            return
        self.before_change()
        self.students.delete(student_id)
        self.attendance.records = [r for r in self.attendance.records if r["student_id"] != student_id]
        self.save_state()
        self.populate_students(self.students.students)
        self.clear_student_form()
        messagebox.showinfo("Deleted", "Student and related attendance records deleted.")

    def search_student(self):
        query = self.student_search.get().strip()
        if not query:
            messagebox.showwarning("Search", "Enter a Student ID or Roll Number.")
            return
        result = self.students.search(query)
        self.student_tree.delete(*self.student_tree.get_children())
        if result:
            self.student_tree.insert("", "end", values=tuple(result.get(k, "") for k in
                ("student_id", "roll_no", "name", "class_name", "semester", "department")))
        else:
            messagebox.showinfo("Search", "No matching student found.")

    def show_attendance(self):
        self.clear_body("Attendance Management")
        top = tk.Frame(self.body, bg=WHITE, padx=15, pady=14,
                       highlightbackground="#E2E8F0", highlightthickness=1)
        top.pack(fill="x")
        self.att_date = tk.StringVar(value=date.today().isoformat())
        self.att_student = tk.StringVar()
        self.att_status = tk.StringVar(value="Present")
        tk.Label(top, text="Date (YYYY-MM-DD)", bg=WHITE, fg=MUTED).grid(row=0, column=0, sticky="w", padx=6)
        tk.Entry(top, textvariable=self.att_date, width=18).grid(row=1, column=0, padx=6, pady=5, ipady=5)
        tk.Label(top, text="Student", bg=WHITE, fg=MUTED).grid(row=0, column=1, sticky="w", padx=6)
        student_options = [f'{s["student_id"]} | {s["name"]}' for s in self.students.students]
        self.att_student_box = ttk.Combobox(top, textvariable=self.att_student,
                                            values=student_options, width=32, state="readonly")
        self.att_student_box.grid(row=1, column=1, padx=6, pady=5, ipady=3)
        tk.Label(top, text="Status", bg=WHITE, fg=MUTED).grid(row=0, column=2, sticky="w", padx=6)
        ttk.Combobox(top, textvariable=self.att_status, values=["Present", "Absent", "Late"],
                     state="readonly", width=14).grid(row=1, column=2, padx=6, pady=5, ipady=3)
        self.action_button(top, "Mark Attendance", self.mark_attendance)
        self.action_button(top, "Update Selected", self.update_attendance, "#0F766E")
        self.action_button(top, "View Date", self.view_daily, "#475569")
        self.action_button(top, "Clear Queue", self.clear_queue, "#64748B")
        tk.Label(self.body, text="Daily Attendance Records", bg=BG, fg=NAVY,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(18, 0))
        self.att_tree = self.make_table(self.body, ("student_id", "name", "date", "status"),
                                        ("Student ID", "Student Name", "Date", "Status"))
        self.view_daily()

    def chosen_student_id(self):
        value = self.att_student.get()
        return value.split(" | ", 1)[0] if " | " in value else ""

    def mark_attendance(self):
        student_id, day, status = self.chosen_student_id(), self.att_date.get().strip(), self.att_status.get()
        if not any(s["student_id"] == student_id for s in self.students.students):
            messagebox.showerror("Student", "Please select a valid student.")
            return
        try:
            date.fromisoformat(day)
        except ValueError:
            messagebox.showerror("Date", "Enter a valid date in YYYY-MM-DD format.")
            return
        self.before_change()
        self.attendance_queue.enqueue({"student_id": student_id, "date": day, "status": status})
        try:
            self.attendance.process_queue(self.attendance_queue)
            self.save_state()
            self.view_daily()
            messagebox.showinfo("Success", "Attendance marked successfully.")
        except ValueError as exc:
            self.undo_stack.pop()
            self.attendance_queue = AttendanceQueue()
            messagebox.showerror("Attendance", str(exc))

    def update_attendance(self):
        selected = self.att_tree.selection()
        if not selected:
            messagebox.showwarning("Select Record", "Select an attendance record first.")
            return
        values = self.att_tree.item(selected[0], "values")
        try:
            self.before_change()
            self.attendance.update(values[0], values[2], self.att_status.get())
            self.save_state()
            self.view_daily()
            messagebox.showinfo("Success", "Attendance updated.")
        except ValueError as exc:
            self.undo_stack.pop()
            messagebox.showerror("Error", str(exc))

    def view_daily(self):
        if not hasattr(self, "att_tree"):
            return
        day = self.att_date.get().strip()
        self.att_tree.delete(*self.att_tree.get_children())
        for record in self.attendance.daily(day):
            student = next((s for s in self.students.students if s["student_id"] == record["student_id"]), None)
            name = student["name"] if student else "Unknown"
            self.att_tree.insert("", "end", values=(record["student_id"], name, record["date"], record["status"]))

    def clear_queue(self):
        self.attendance_queue = AttendanceQueue()
        messagebox.showinfo("Queue", "Pending attendance queue cleared.")

    def show_reports(self):
        self.clear_body("Attendance Reports")
        top = tk.Frame(self.body, bg=WHITE, padx=15, pady=12,
                       highlightbackground="#E2E8F0", highlightthickness=1)
        top.pack(fill="x")
        self.report_query = tk.StringVar()
        tk.Label(top, text="Enter Student ID", bg=WHITE, fg=MUTED).pack(side="left", padx=6)
        tk.Entry(top, textvariable=self.report_query, width=22).pack(side="left", padx=6, ipady=6)
        self.action_button(top, "Generate Student Report", self.generate_report)
        self.action_button(top, "Low Attendance (<75%)", self.show_low_attendance, "#D97706")
        self.report_area = tk.Frame(self.body, bg=BG)
        self.report_area.pack(fill="both", expand=True, pady=15)
        tk.Label(self.report_area, text="Select a report to view attendance statistics.",
                 bg=BG, fg=MUTED, font=("Segoe UI", 11)).pack(anchor="w")

    def generate_report(self):
        student_id = self.report_query.get().strip()
        student = next((s for s in self.students.students if s["student_id"] == student_id), None)
        if not student:
            messagebox.showerror("Report", "Student ID not found.")
            return
        from reports import make_student_report
        report = make_student_report(self.attendance.records, student_id)
        for w in self.report_area.winfo_children():
            w.destroy()
        tk.Label(self.report_area, text=f'{student["name"]}  |  Roll No: {student["roll_no"]}',
                 bg=BG, fg=NAVY, font=("Segoe UI", 15, "bold")).pack(anchor="w", pady=8)
        lines = [
            f'Total Attendance Records: {report["total"]}',
            f'Present Days: {report["present"]}',
            f'Late Days: {report["late"]}',
            f'Absent Days: {report["absent"]}',
            f'Attendance Percentage: {report["percentage"]:.1f}%'
        ]
        for line in lines:
            tk.Label(self.report_area, text=line, bg=WHITE, fg=TEXT,
                     font=("Segoe UI", 11), padx=16, pady=10,
                     anchor="w").pack(fill="x", pady=3)
        if report["total"] and report["percentage"] < 75:
            tk.Label(self.report_area, text="WARNING: Attendance is below 75%.",
                     bg="#FEE2E2", fg="#991B1B", font=("Segoe UI", 10, "bold"),
                     padx=12, pady=10).pack(fill="x", pady=8)

    def show_low_attendance(self):
        for w in self.report_area.winfo_children():
            w.destroy()
        low = low_attendance_students(self.students.students, self.attendance.records)
        if not low:
            tk.Label(self.report_area, text="No students are below the 75% threshold.",
                     bg=BG, fg="#047857", font=("Segoe UI", 11, "bold")).pack(anchor="w")
            return
        tree = self.make_table(self.report_area, ("student_id", "name", "percentage"),
                               ("Student ID", "Name", "Attendance %"), height=10)
        for student, report in low:
            tree.insert("", "end", values=(student["student_id"], student["name"],
                                           f'{report["percentage"]:.1f}%'))


if __name__ == "__main__":
    root = tk.Tk()
    app = AttendanceApp(root)
    root.mainloop()

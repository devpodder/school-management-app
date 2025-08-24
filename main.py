

import sqlite3
import customtkinter as ctk
from tkinter import ttk, messagebox, simpledialog
import calendar
from datetime import datetime, date
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch

# --- DATABASE SETUP ---
def setup_database():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, parent_name TEXT, contact_phone TEXT, contact_email TEXT, application_date TEXT, status TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS teachers (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, subject TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS lesson_plans (id INTEGER PRIMARY KEY AUTOINCREMENT, teacher_id INTEGER, lesson_date TEXT, title TEXT, details TEXT, status TEXT, FOREIGN KEY (teacher_id) REFERENCES teachers (id))")
    cursor.execute("CREATE TABLE IF NOT EXISTS fees (id INTEGER PRIMARY KEY AUTOINCREMENT, student_id INTEGER, total_amount REAL, amount_paid REAL, due_date TEXT, status TEXT, FOREIGN KEY (student_id) REFERENCES students (id))")
    cursor.execute("CREATE TABLE IF NOT EXISTS grades (id INTEGER PRIMARY KEY AUTOINCREMENT, student_id INTEGER, subject TEXT, marks_obtained REAL, total_marks REAL, grade TEXT, FOREIGN KEY (student_id) REFERENCES students (id))")
    
    cursor.execute("SELECT COUNT(*) from teachers")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO teachers (name, subject) VALUES (?, ?)", ('Dr. Alan Grant', 'Paleontology'))
        cursor.execute("INSERT INTO teachers (name, subject) VALUES (?, ?)", ('Dr. Ian Malcolm', 'Mathematics'))
    conn.commit()
    conn.close()

# --- MAIN APPLICATION ---
class SchoolApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("School Management System")
        self.geometry("1200x750")
        self.db_conn = sqlite3.connect('school.db')
        self.db_cursor = self.db_conn.cursor()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- SIDEBAR ---
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, rowspan=7, sticky="nsew")
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="School ERP", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        self.admissions_button = ctk.CTkButton(self.sidebar_frame, text="Admissions", command=self.show_admissions_frame)
        self.admissions_button.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.schedule_button = ctk.CTkButton(self.sidebar_frame, text="Schedules", command=self.show_schedule_frame)
        self.schedule_button.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        self.fees_button = ctk.CTkButton(self.sidebar_frame, text="Fees", command=self.show_fees_frame)
        self.fees_button.grid(row=3, column=0, padx=20, pady=10, sticky="ew")
        self.reports_button = ctk.CTkButton(self.sidebar_frame, text="Report Cards", command=self.show_reports_frame)
        self.reports_button.grid(row=4, column=0, padx=20, pady=10, sticky="ew")

        # Creator Label
        self.sidebar_frame.grid_rowconfigure(5, weight=1) # Add empty row for spacing
        self.creator_label = ctk.CTkLabel(self.sidebar_frame, text="Created by Debarshi", font=ctk.CTkFont(size=12, slant="italic"))
        self.creator_label.grid(row=6, column=0, padx=20, pady=(10, 20), sticky="s")

        # --- CONTENT FRAMES ---
        self.admissions_frame = ctk.CTkFrame(self, corner_radius=10)
        self.schedule_frame = ctk.CTkFrame(self, corner_radius=10)
        self.fees_frame = ctk.CTkFrame(self, corner_radius=10)
        self.reports_frame = ctk.CTkFrame(self, corner_radius=10)

        self.create_admissions_widgets()
        self.create_schedule_widgets()
        self.create_fees_widgets()
        self.create_reports_widgets()

        self.show_admissions_frame()

    def show_admissions_frame(self):
        self.schedule_frame.grid_forget(); self.fees_frame.grid_forget(); self.reports_frame.grid_forget()
        self.admissions_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.load_students()

    def show_schedule_frame(self):
        self.admissions_frame.grid_forget(); self.fees_frame.grid_forget(); self.reports_frame.grid_forget()
        self.schedule_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.load_teachers()

    def show_fees_frame(self):
        self.admissions_frame.grid_forget(); self.schedule_frame.grid_forget(); self.reports_frame.grid_forget()
        self.fees_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.load_fees()

    def show_reports_frame(self):
        self.admissions_frame.grid_forget(); self.schedule_frame.grid_forget(); self.fees_frame.grid_forget()
        self.reports_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.load_report_students()

    # All other modules are defined below, complete and within the class

    def create_admissions_widgets(self):
        self.admissions_frame.grid_columnconfigure(0, weight=1)
        self.admissions_frame.grid_rowconfigure(1, weight=1)
        form_frame = ctk.CTkFrame(self.admissions_frame)
        form_frame.grid(row=0, column=0, padx=15, pady=15, sticky="ew")
        form_frame.grid_columnconfigure((0, 1, 2), weight=1)
        self.name_entry = ctk.CTkEntry(form_frame, placeholder_text="Student Name")
        self.name_entry.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        self.parent_entry = ctk.CTkEntry(form_frame, placeholder_text="Parent/Guardian Name")
        self.parent_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        self.phone_entry = ctk.CTkEntry(form_frame, placeholder_text="Contact Phone")
        self.phone_entry.grid(row=0, column=2, padx=10, pady=10, sticky="ew")
        self.email_entry = ctk.CTkEntry(form_frame, placeholder_text="Contact Email")
        self.email_entry.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
        self.status_menu = ctk.CTkOptionMenu(form_frame, values=["Applied", "Interviewing", "Admitted", "Rejected"])
        self.status_menu.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        self.save_button = ctk.CTkButton(form_frame, text="Add New Applicant", command=self.add_student)
        self.save_button.grid(row=1, column=2, padx=10, pady=10, sticky="ew")
        tree_frame = ctk.CTkFrame(self.admissions_frame)
        tree_frame.grid(row=1, column=0, padx=15, pady=15, sticky="nsew")
        tree_frame.grid_rowconfigure(0, weight=1); tree_frame.grid_columnconfigure(0, weight=1)
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", background="#2a2d2e", foreground="white", rowheight=25, fieldbackground="#343638", bordercolor="#343638", borderwidth=0)
        style.map('Treeview', background=[('selected', '#22559b')])
        style.configure("Treeview.Heading", background="#565b5e", foreground="white", relief="flat")
        style.map("Treeview.Heading", background=[('active', '#3484F0')])
        self.student_tree = ttk.Treeview(tree_frame, columns=("ID", "Name", "Parent", "Phone", "Email", "Status"), show='headings')
        self.student_tree.grid(row=0, column=0, sticky="nsew")
        self.student_tree.heading("ID", text="ID"); self.student_tree.column("ID", width=50)
        self.student_tree.heading("Name", text="Student Name"); self.student_tree.column("Name", width=200)
        self.student_tree.heading("Parent", text="Parent/Guardian"); self.student_tree.column("Parent", width=200)
        self.student_tree.heading("Phone", text="Phone"); self.student_tree.column("Phone", width=120)
        self.student_tree.heading("Email", text="Email"); self.student_tree.column("Email", width=200)
        self.student_tree.heading("Status", text="Status"); self.student_tree.column("Status", width=100)

    def add_student(self):
        name = self.name_entry.get()
        if not name: messagebox.showerror("Input Error", "Student Name is required."); return
        try:
            self.db_cursor.execute("INSERT INTO students (name, parent_name, contact_phone, contact_email, status, application_date) VALUES (?, ?, ?, ?, ?, date('now'))", (name, self.parent_entry.get(), self.phone_entry.get(), self.email_entry.get(), self.status_menu.get()))
            self.db_conn.commit()
            messagebox.showinfo("Success", "Applicant added successfully!")
            self.load_students()
        except sqlite3.Error as e: messagebox.showerror("Database Error", f"An error occurred: {e}")

    def load_students(self):
        for item in self.student_tree.get_children(): self.student_tree.delete(item)
        self.db_cursor.execute("SELECT id, name, parent_name, contact_phone, contact_email, status FROM students ORDER BY id DESC")
        for row in self.db_cursor.fetchall(): self.student_tree.insert("", "end", values=row)

    def create_schedule_widgets(self):
        self.schedule_frame.grid_columnconfigure(0, weight=1); self.schedule_frame.grid_columnconfigure(1, weight=2); self.schedule_frame.grid_rowconfigure(1, weight=1)
        controls_frame = ctk.CTkFrame(self.schedule_frame)
        controls_frame.grid(row=0, column=0, columnspan=2, padx=15, pady=15, sticky="ew")
        self.teacher_menu = ctk.CTkOptionMenu(controls_frame, values=[], command=self.on_teacher_selected)
        self.teacher_menu.pack(side="left", padx=10)
        self.month_label = ctk.CTkLabel(controls_frame, text="", font=ctk.CTkFont(size=16))
        self.month_label.pack(side="left", expand=True)
        self.calendar_frame = ctk.CTkFrame(self.schedule_frame)
        self.calendar_frame.grid(row=1, column=0, padx=15, pady=15, sticky="nsew")
        self.details_frame = ctk.CTkFrame(self.schedule_frame)
        self.details_frame.grid(row=1, column=1, padx=15, pady=15, sticky="nsew")
        self.details_label = ctk.CTkLabel(self.details_frame, text="Select a Date", font=ctk.CTkFont(size=18))
        self.details_label.pack(pady=10)
        self.details_text = ctk.CTkTextbox(self.details_frame, height=200, state="disabled")
        self.details_text.pack(fill="both", expand=True, padx=10, pady=10)
        self.current_date = datetime.now()
        self.selected_teacher_id = None

    def load_teachers(self):
        self.db_cursor.execute("SELECT id, name FROM teachers")
        teachers = self.db_cursor.fetchall()
        self.teacher_map = {name: id for id, name in teachers}
        teacher_names = list(self.teacher_map.keys())
        self.teacher_menu.configure(values=teacher_names)
        if teacher_names:
            self.teacher_menu.set(teacher_names[0])
            self.on_teacher_selected(teacher_names[0])

    def on_teacher_selected(self, teacher_name):
        self.selected_teacher_id = self.teacher_map[teacher_name]
        self.draw_calendar()

    def draw_calendar(self):
        for widget in self.calendar_frame.winfo_children(): widget.destroy()
        year, month = self.current_date.year, self.current_date.month
        self.month_label.configure(text=f"{calendar.month_name[month]} {year}")
        cal = calendar.Calendar()
        month_days = cal.monthdayscalendar(year, month)
        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for i, day in enumerate(days): ctk.CTkLabel(self.calendar_frame, text=day).grid(row=0, column=i, padx=5, pady=5)
        for r, week in enumerate(month_days, 1):
            for c, day in enumerate(week):
                if day == 0: continue
                date_str = f"{year}-{month:02d}-{day:02d}"
                cell = ctk.CTkFrame(self.calendar_frame, border_width=1)
                cell.grid(row=r, column=c, padx=2, pady=2, sticky="nsew")
                label = ctk.CTkLabel(cell, text=str(day))
                label.pack()
                self.db_cursor.execute("SELECT title FROM lesson_plans WHERE teacher_id=? AND lesson_date=?", (self.selected_teacher_id, date_str))
                plan = self.db_cursor.fetchone()
                if plan: ctk.CTkLabel(cell, text=plan[0], font=ctk.CTkFont(size=9), text_color="cyan").pack()
                label.bind("<Button-1>", lambda e, d=date_str: self.on_date_click(d))
                cell.bind("<Button-1>", lambda e, d=date_str: self.on_date_click(d))

    def on_date_click(self, date_str):
        self.details_label.configure(text=f"Lesson Plan for {date_str}")
        self.details_text.configure(state="normal")
        self.details_text.delete("1.0", "end")
        self.db_cursor.execute("SELECT title, details, status FROM lesson_plans WHERE teacher_id=? AND lesson_date=?", (self.selected_teacher_id, date_str))
        plan = self.db_cursor.fetchone()
        if plan: self.details_text.insert("1.0", f"Title: {plan[0]}\nStatus: {plan[2]}\n\nDetails:\n{plan[1]}")
        else: self.details_text.insert("1.0", "No lesson plan found for this date.")
        self.details_text.configure(state="disabled")

    def create_fees_widgets(self):
        self.fees_frame.grid_columnconfigure(0, weight=1)
        self.fees_frame.grid_rowconfigure(1, weight=1)
        controls_frame = ctk.CTkFrame(self.fees_frame)
        controls_frame.grid(row=0, column=0, padx=15, pady=15, sticky="ew")
        ctk.CTkButton(controls_frame, text="Assign New Fee", command=self.assign_fee).pack(side="left", padx=10)
        ctk.CTkButton(controls_frame, text="Record Payment", command=self.record_payment).pack(side="left", padx=10)
        ctk.CTkButton(controls_frame, text="Generate Overdue Reminders", command=self.generate_reminders).pack(side="right", padx=10)
        tree_frame = ctk.CTkFrame(self.fees_frame)
        tree_frame.grid(row=1, column=0, padx=15, pady=15, sticky="nsew")
        tree_frame.grid_rowconfigure(0, weight=1); tree_frame.grid_columnconfigure(0, weight=1)
        self.fees_tree = ttk.Treeview(tree_frame, columns=("FeeID", "StudentName", "Total", "Paid", "Balance", "DueDate", "Status"), show='headings')
        self.fees_tree.grid(row=0, column=0, sticky="nsew")
        self.fees_tree.heading("FeeID", text="Fee ID"); self.fees_tree.column("FeeID", width=60)
        self.fees_tree.heading("StudentName", text="Student"); self.fees_tree.column("StudentName", width=200)
        self.fees_tree.heading("Total", text="Total Amt"); self.fees_tree.column("Total", width=100)
        self.fees_tree.heading("Paid", text="Amt Paid"); self.fees_tree.column("Paid", width=100)
        self.fees_tree.heading("Balance", text="Balance"); self.fees_tree.column("Balance", width=100)
        self.fees_tree.heading("DueDate", text="Due Date"); self.fees_tree.column("DueDate", width=120)
        self.fees_tree.heading("Status", text="Status"); self.fees_tree.column("Status", width=120)

    def load_fees(self):
        for item in self.fees_tree.get_children(): self.fees_tree.delete(item)
        self.db_cursor.execute("SELECT f.id, s.name, f.total_amount, f.amount_paid, (f.total_amount - f.amount_paid), f.due_date, f.status FROM fees f JOIN students s ON f.student_id = s.id ORDER BY f.due_date DESC")
        for row in self.db_cursor.fetchall(): self.fees_tree.insert("", "end", values=row)

    def assign_fee(self):
        student_id = simpledialog.askstring("Input", "Enter Student ID:", parent=self)
        total_amount = simpledialog.askstring("Input", "Enter Total Fee Amount:", parent=self)
        due_date = simpledialog.askstring("Input", "Enter Due Date (YYYY-MM-DD):", parent=self)
        if student_id and total_amount and due_date: 
            try:
                self.db_cursor.execute("INSERT INTO fees (student_id, total_amount, amount_paid, due_date, status) VALUES (?, ?, 0, ?, 'Unpaid')", (student_id, float(total_amount), due_date))
                self.db_conn.commit(); self.load_fees(); messagebox.showinfo("Success", "Fee assigned successfully.")
            except sqlite3.Error as e: messagebox.showerror("Database Error", f"Failed to assign fee: {e}")

    def record_payment(self):
        selected_item = self.fees_tree.focus()
        if not selected_item: messagebox.showerror("Selection Error", "Please select a fee record."); return
        fee_id = self.fees_tree.item(selected_item)['values'][0]
        payment = simpledialog.askstring("Input", f"Enter payment for Fee ID {fee_id}:", parent=self)
        if payment:
            try:
                self.db_cursor.execute("UPDATE fees SET amount_paid = amount_paid + ? WHERE id = ?", (float(payment), fee_id))
                self.db_cursor.execute("UPDATE fees SET status = CASE WHEN amount_paid >= total_amount THEN 'Paid' ELSE 'Partially Paid' END WHERE id = ?", (fee_id,))
                self.db_conn.commit(); self.load_fees(); messagebox.showinfo("Success", "Payment recorded.")
            except sqlite3.Error as e: messagebox.showerror("Database Error", f"Failed to record payment: {e}")

    def generate_reminders(self):
        self.db_cursor.execute("SELECT s.name, f.total_amount, f.amount_paid, f.due_date FROM fees f JOIN students s ON f.student_id = s.id WHERE f.status NOT LIKE '%Paid%' AND f.due_date < ?", (date.today(),))
        overdue = self.db_cursor.fetchall()
        if not overdue: messagebox.showinfo("No Reminders", "No overdue fees found."); return
        count = 0
        for name, total, paid, due in overdue:
            with open(f"Reminder_For_{name.replace(' ', '_')}_{date.today()}.txt", "w") as f:
                f.write(f"Subject: Overdue Fee Reminder\n\nDear {name},\n\nThis is a reminder that your fee payment is overdue.\nDue Date: {due}\nTotal: {total}\nPaid: {paid}\nBalance: {total - paid}\n\nPlease make the payment at your earliest convenience.\n\nSincerely,\nSchool Administration")
            count += 1
        messagebox.showinfo("Success", f"{count} reminder files generated.")

    def create_reports_widgets(self):
        self.reports_frame.grid_columnconfigure(0, weight=2); self.reports_frame.grid_columnconfigure(1, weight=1); self.reports_frame.grid_rowconfigure(0, weight=1)
        
        # Left side for student selection and grade entry
        left_frame = ctk.CTkFrame(self.reports_frame)
        left_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
        left_frame.grid_rowconfigure(1, weight=1); left_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(left_frame, text="Manage Grades", font=ctk.CTkFont(size=16)).grid(row=0, column=0, padx=10, pady=10)
        self.report_student_menu = ctk.CTkOptionMenu(left_frame, values=[], command=self.load_grades_for_student)
        self.report_student_menu.grid(row=0, column=1, padx=10, pady=10)

        self.grades_tree = ttk.Treeview(left_frame, columns=("Subject", "Marks", "Total", "Grade"), show='headings')
        self.grades_tree.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
        self.grades_tree.heading("Subject", text="Subject"); self.grades_tree.heading("Marks", text="Marks Obtained"); self.grades_tree.heading("Total", text="Total Marks"); self.grades_tree.heading("Grade", text="Grade")

        # Right side for actions
        right_frame = ctk.CTkFrame(self.reports_frame)
        right_frame.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")
        ctk.CTkButton(right_frame, text="Add Grade", command=self.add_grade).pack(pady=20, padx=20, fill="x")
        ctk.CTkButton(right_frame, text="Generate PDF Report Card", command=self.generate_report_pdf).pack(pady=20, padx=20, fill="x")

    def load_report_students(self):
        self.db_cursor.execute("SELECT id, name FROM students WHERE status='Admitted'")
        students = self.db_cursor.fetchall()
        self.report_student_map = {name: id for id, name in students}
        student_names = list(self.report_student_map.keys())
        self.report_student_menu.configure(values=student_names)
        if student_names: self.report_student_menu.set(student_names[0]); self.load_grades_for_student(student_names[0])

    def load_grades_for_student(self, student_name):
        student_id = self.report_student_map.get(student_name)
        for item in self.grades_tree.get_children(): self.grades_tree.delete(item)
        if student_id:
            self.db_cursor.execute("SELECT subject, marks_obtained, total_marks, grade FROM grades WHERE student_id=?", (student_id,))
            for row in self.db_cursor.fetchall(): self.grades_tree.insert("", "end", values=row)

    def add_grade(self):
        student_name = self.report_student_menu.get()
        if not student_name: messagebox.showerror("Error", "Select a student first."); return
        student_id = self.report_student_map[student_name]
        subject = simpledialog.askstring("Input", "Enter Subject:", parent=self)
        marks = simpledialog.askstring("Input", "Enter Marks Obtained:", parent=self)
        total = simpledialog.askstring("Input", "Enter Total Marks:", parent=self)
        grade = simpledialog.askstring("Input", "Enter Grade (e.g., A+):", parent=self)
        if subject and marks and total and grade:
            try:
                self.db_cursor.execute("INSERT INTO grades (student_id, subject, marks_obtained, total_marks, grade) VALUES (?, ?, ?, ?, ?)", (student_id, subject, float(marks), float(total), grade))
                self.db_conn.commit(); self.load_grades_for_student(student_name)
                messagebox.showinfo("Success", "Grade added.")
            except sqlite3.Error as e: messagebox.showerror("Database Error", f"Failed to add grade: {e}")

    def generate_report_pdf(self):
        student_name = self.report_student_menu.get()
        if not student_name: messagebox.showerror("Error", "Select a student first."); return
        student_id = self.report_student_map[student_name]
        
        self.db_cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
        student_details = self.db_cursor.fetchone()
        self.db_cursor.execute("SELECT subject, marks_obtained, total_marks, grade FROM grades WHERE student_id=?", (student_id,))
        grades = self.db_cursor.fetchall()

        filename = f"Report_Card_{student_name.replace(' ', '_')}.pdf"
        c = canvas.Canvas(filename, pagesize=letter)
        width, height = letter

        # Draw Header
        c.setFont("Helvetica-Bold", 24)
        c.drawCentredString(width / 2.0, height - inch, "Official Report Card")
        c.setFont("Helvetica", 12)
        c.drawCentredString(width / 2.0, height - 1.25 * inch, "Springfield Elementary School")
        c.line(inch, height - 1.5 * inch, width - inch, height - 1.5 * inch)

        # Student Info
        c.setFont("Helvetica-Bold", 14)
        c.drawString(inch, height - 2 * inch, f"Student: {student_details[1]}")
        c.drawString(inch, height - 2.25 * inch, f"Parent/Guardian: {student_details[2]}")
        c.drawString(width - 3*inch, height - 2 * inch, f"Date: {date.today()}")

        # Grades Table
        c.setFont("Helvetica-Bold", 12)
        y = height - 3 * inch
        c.drawString(inch, y, "Subject")
        c.drawString(inch * 3, y, "Marks Obtained")
        c.drawString(inch * 5, y, "Total Marks")
        c.drawString(inch * 7, y, "Grade")
        c.line(inch, y - 0.1 * inch, width - inch, y - 0.1 * inch)
        
        c.setFont("Helvetica", 12)
        y -= 0.3 * inch
        total_marks = 0
        total_obtained = 0
        for subject, marks, total, grade_val in grades:
            c.drawString(inch, y, subject)
            c.drawString(inch * 3, y, str(marks))
            c.drawString(inch * 5, y, str(total))
            c.drawString(inch * 7, y, grade_val)
            total_obtained += marks
            total_marks += total
            y -= 0.3 * inch

        # Footer / Summary
        c.line(inch, y, width - inch, y)
        y -= 0.3 * inch
        c.setFont("Helvetica-Bold", 12)
        c.drawString(inch, y, "Summary")
        c.setFont("Helvetica", 12)
        c.drawString(inch * 3, y, f"{total_obtained}")
        c.drawString(inch * 5, y, f"{total_marks}")
        if total_marks > 0:
            percentage = (total_obtained / total_marks) * 100
            c.drawString(inch * 7, y, f"{percentage:.2f}%")

        c.save()
        messagebox.showinfo("Success", f"Report card saved as {filename}")

    def on_closing(self):
        if self.db_conn: self.db_conn.close()
        self.destroy()

if __name__ == "__main__":
    setup_database()
    app = SchoolApp()
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    app.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


# ----------------- DATABASE SETUP -----------------
def connect_db():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS student(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            roll TEXT,
            course TEXT,
            contact TEXT
        )
    ''')
    conn.commit()
    conn.close()


connect_db()


# ----------------- MAIN CLASS -----------------
class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎓 Student Management System")
        self.root.geometry("800x500")
        self.root.resizable(False, False)

        # ----------------- VARIABLES -----------------
        self.name_var = tk.StringVar()
        self.roll_var = tk.StringVar()
        self.course_var = tk.StringVar()
        self.contact_var = tk.StringVar()

        # ----------------- TITLE -----------------
        title = tk.Label(root, text="Student Management System", font=("Arial", 20, "bold"), bg="navy", fg="white")
        title.pack(side=tk.TOP, fill=tk.X)

        # ----------------- ENTRY FRAME -----------------
        entry_frame = tk.Frame(root, bd=2, relief=tk.RIDGE, padx=10, pady=10)
        entry_frame.place(x=20, y=60, width=350, height=420)

        tk.Label(entry_frame, text="Name:", font=("Arial", 12)).grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(entry_frame, textvariable=self.name_var, font=("Arial", 12)).grid(row=0, column=1, pady=5)

        tk.Label(entry_frame, text="Roll No:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=5)
        tk.Entry(entry_frame, textvariable=self.roll_var, font=("Arial", 12)).grid(row=1, column=1, pady=5)

        tk.Label(entry_frame, text="Course:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", pady=5)
        tk.Entry(entry_frame, textvariable=self.course_var, font=("Arial", 12)).grid(row=2, column=1, pady=5)

        tk.Label(entry_frame, text="Contact:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", pady=5)
        tk.Entry(entry_frame, textvariable=self.contact_var, font=("Arial", 12)).grid(row=3, column=1, pady=5)

        # Buttons
        tk.Button(entry_frame, text="Add", width=10, bg="green", fg="white", command=self.add_student).grid(row=4,
                                                                                                            column=0,
                                                                                                            pady=10)
        tk.Button(entry_frame, text="Update", width=10, bg="blue", fg="white", command=self.update_student).grid(row=4,
                                                                                                                 column=1)
        tk.Button(entry_frame, text="Delete", width=10, bg="red", fg="white", command=self.delete_student).grid(row=5,
                                                                                                                column=0,
                                                                                                                pady=5)
        tk.Button(entry_frame, text="Clear", width=10, bg="gray", fg="white", command=self.clear_fields).grid(row=5,
                                                                                                              column=1)

        # ----------------- TABLE FRAME -----------------
        table_frame = tk.Frame(root, bd=2, relief=tk.RIDGE)
        table_frame.place(x=400, y=60, width=380, height=420)

        scroll_y = tk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.student_table = ttk.Treeview(table_frame, columns=("id", "name", "roll", "course", "contact"),
                                          yscrollcommand=scroll_y.set)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("id", text="ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("roll", text="Roll No")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("contact", text="Contact")
        self.student_table["show"] = "headings"

        self.student_table.column("id", width=30)
        self.student_table.column("name", width=100)
        self.student_table.column("roll", width=70)
        self.student_table.column("course", width=80)
        self.student_table.column("contact", width=90)

        self.student_table.pack(fill=tk.BOTH, expand=1)
        self.student_table.bind("<ButtonRelease-1>", self.get_selected_row)

        self.display_all()

    # ----------------- FUNCTIONS -----------------
    def add_student(self):
        if self.name_var.get() == "" or self.roll_var.get() == "":
            messagebox.showerror("Error", "All fields are required")
            return
        conn = sqlite3.connect("students.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO student(name, roll, course, contact) VALUES (?, ?, ?, ?)",
                    (self.name_var.get(), self.roll_var.get(), self.course_var.get(), self.contact_var.get()))
        conn.commit()
        conn.close()
        self.display_all()
        self.clear_fields()
        messagebox.showinfo("Success", "Student added successfully")

    def display_all(self):
        conn = sqlite3.connect("students.db")
        cur = conn.cursor()
        cur.execute("SELECT * FROM student")
        rows = cur.fetchall()
        self.student_table.delete(*self.student_table.get_children())
        for row in rows:
            self.student_table.insert("", tk.END, values=row)
        conn.close()

    def get_selected_row(self, event):
        selected = self.student_table.focus()
        values = self.student_table.item(selected, 'values')
        if values:
            self.clear_fields()
            self.name_var.set(values[1])
            self.roll_var.set(values[2])
            self.course_var.set(values[3])
            self.contact_var.set(values[4])

    def update_student(self):
        selected = self.student_table.focus()
        values = self.student_table.item(selected, 'values')
        if not values:
            messagebox.showerror("Error", "No student selected")
            return
        conn = sqlite3.connect("students.db")
        cur = conn.cursor()
        cur.execute("""
            UPDATE student
            SET name=?, roll=?, course=?, contact=?
            WHERE id=?
        """, (self.name_var.get(), self.roll_var.get(), self.course_var.get(), self.contact_var.get(), values[0]))
        conn.commit()
        conn.close()
        self.display_all()
        messagebox.showinfo("Updated", "Student record updated")

    def delete_student(self):
        selected = self.student_table.focus()
        values = self.student_table.item(selected, 'values')
        if not values:
            messagebox.showerror("Error", "No student selected")
            return
        conn = sqlite3.connect("students.db")
        cur = conn.cursor()
        cur.execute("DELETE FROM student WHERE id=?", (values[0],))
        conn.commit()
        conn.close()
        self.display_all()
        self.clear_fields()
        messagebox.showinfo("Deleted", "Student record deleted")

    def clear_fields(self):
        self.name_var.set("")
        self.roll_var.set("")
        self.course_var.set("")
        self.contact_var.set("")


# ----------------- RUN APP -----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()

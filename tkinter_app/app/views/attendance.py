import tkinter as tk
from tkinter import ttk, messagebox
from app.services.employee_service import EmployeeService

class AttendanceView(ttk.Frame):
    def __init__(self, parent, user):
        super().__init__(parent)
        self.user = user
        self.employee_service = EmployeeService()
        self.employees = []
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        # Title
        ttk.Label(self, text="Attendance Management", style="Title.TLabel").pack(pady=10)

        # Form Frame
        form_frame = ttk.Frame(self)
        form_frame.pack(pady=10, fill=tk.X)

        # Employee
        ttk.Label(form_frame, text="Employee:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.E)
        self.emp_var = tk.StringVar()
        self.emp_cb = ttk.Combobox(form_frame, textvariable=self.emp_var, state="readonly", width=30)
        self.emp_cb.grid(row=0, column=1, padx=5, pady=5)

        # Date
        ttk.Label(form_frame, text="Date (YYYY-MM-DD):").grid(row=0, column=2, padx=5, pady=5, sticky=tk.E)
        self.date_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.date_var).grid(row=0, column=3, padx=5, pady=5)

        # Status
        ttk.Label(form_frame, text="Status:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.E)
        self.status_var = tk.StringVar()
        self.status_cb = ttk.Combobox(form_frame, textvariable=self.status_var, state="readonly", values=["Present", "Absent", "Late"])
        self.status_cb.grid(row=1, column=1, padx=5, pady=5)

        # Buttons
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=2, column=0, columnspan=4, pady=10)

        ttk.Button(btn_frame, text="Mark Attendance", command=self.mark_attendance).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Filter by Date", command=self.load_attendance).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side=tk.LEFT, padx=5)

        # Treeview (Data Grid)
        self.tree = ttk.Treeview(self, columns=("ID", "Employee", "Date", "Status"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Employee", text="Employee")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Status", text="Status")
        
        self.tree.column("ID", width=30)
        
        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)

    def load_data(self):
        # Load Employees
        self.employees = self.employee_service.get_all_employees()
        self.emp_cb['values'] = [e.name for e in self.employees]
        self.load_attendance()

    def load_attendance(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        date_filter = self.date_var.get()
        if not date_filter:
            date_filter = None
            
        attendance_records = self.employee_service.get_attendance(date=date_filter)
        
        # We need employee names, so let's map them
        emp_map = {e.id: e.name for e in self.employees}
        
        for record in attendance_records:
            # record: id, employee_id, date, status
            emp_name = emp_map.get(record[1], "Unknown")
            self.tree.insert("", tk.END, values=(record[0], emp_name, record[2], record[3]))

    def on_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, 'values')
            self.selected_id = values[0]
            self.emp_var.set(values[1])
            self.date_var.set(values[2])
            self.status_var.set(values[3])

    def clear_form(self):
        self.emp_var.set("")
        self.date_var.set("")
        self.status_var.set("")
        self.selected_id = None
        for item in self.tree.selection():
            self.tree.selection_remove(item)
        self.load_attendance()

    def get_selected_emp_id(self):
        emp_name = self.emp_var.get()
        if emp_name:
            emp = next((e for e in self.employees if e.name == emp_name), None)
            if emp:
                return emp.id
        return None

    def mark_attendance(self):
        emp_id = self.get_selected_emp_id()
        if not emp_id:
            messagebox.showerror("Error", "Please select an employee")
            return
            
        date = self.date_var.get()
        status = self.status_var.get()
        
        if not date or not status:
            messagebox.showerror("Error", "Date and Status are required")
            return
            
        if self.employee_service.mark_attendance(emp_id, date, status):
            messagebox.showinfo("Success", "Attendance marked successfully")
            self.clear_form()
            self.load_attendance()
        else:
            messagebox.showerror("Error", "Failed to mark attendance.")

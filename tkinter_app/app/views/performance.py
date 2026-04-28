import tkinter as tk
from tkinter import ttk, messagebox
from app.services.employee_service import EmployeeService

class PerformanceView(ttk.Frame):
    def __init__(self, parent, user):
        super().__init__(parent)
        self.user = user
        self.employee_service = EmployeeService()
        self.employees = []
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        # Title
        ttk.Label(self, text="Performance Evaluation", style="Title.TLabel").pack(pady=10)

        # Form Frame
        form_frame = ttk.Frame(self)
        form_frame.pack(pady=10, fill=tk.X)

        # Employee
        ttk.Label(form_frame, text="Employee:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.E)
        self.emp_var = tk.StringVar()
        self.emp_cb = ttk.Combobox(form_frame, textvariable=self.emp_var, state="readonly", width=30)
        self.emp_cb.grid(row=0, column=1, padx=5, pady=5)

        # Period
        ttk.Label(form_frame, text="Period (e.g., Q1 2023):").grid(row=0, column=2, padx=5, pady=5, sticky=tk.E)
        self.period_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.period_var).grid(row=0, column=3, padx=5, pady=5)

        # Rating
        ttk.Label(form_frame, text="Rating (1-5):").grid(row=1, column=0, padx=5, pady=5, sticky=tk.E)
        self.rating_var = tk.IntVar()
        ttk.Entry(form_frame, textvariable=self.rating_var).grid(row=1, column=1, padx=5, pady=5)

        # Comments
        ttk.Label(form_frame, text="Comments:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.E)
        self.comments_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.comments_var, width=50).grid(row=2, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W)

        # Buttons
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=4, pady=10)

        ttk.Button(btn_frame, text="Add Evaluation", command=self.add_eval).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Filter by Employee", command=lambda: self.load_data(filter_emp=True)).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side=tk.LEFT, padx=5)

        # Treeview (Data Grid)
        self.tree = ttk.Treeview(self, columns=("ID", "Employee", "Period", "Rating", "Comments"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Employee", text="Employee")
        self.tree.heading("Period", text="Period")
        self.tree.heading("Rating", text="Rating")
        self.tree.heading("Comments", text="Comments")
        
        self.tree.column("ID", width=30)
        self.tree.column("Rating", width=50)
        
        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)

    def load_data(self, filter_emp=False):
        # Load Employees
        if not self.employees:
            self.employees = self.employee_service.get_all_employees()
            self.emp_cb['values'] = [e.name for e in self.employees]
        
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        emp_id = None
        if filter_emp:
            emp_id = self.get_selected_emp_id()
            
        records = self.employee_service.get_performance(employee_id=emp_id)
        
        for record in records:
            # record: p.id, p.employee_id, p.period, p.rating, p.comments, e.name
            self.tree.insert("", tk.END, values=(record[0], record[5], record[2], record[3], record[4]))

    def clear_form(self):
        self.emp_var.set("")
        self.period_var.set("")
        self.rating_var.set(0)
        self.comments_var.set("")
        self.load_data()

    def get_selected_emp_id(self):
        emp_name = self.emp_var.get()
        if emp_name:
            emp = next((e for e in self.employees if e.name == emp_name), None)
            if emp:
                return emp.id
        return None

    def add_eval(self):
        emp_id = self.get_selected_emp_id()
        if not emp_id:
            messagebox.showerror("Error", "Please select an employee")
            return
            
        period = self.period_var.get()
        rating = self.rating_var.get()
        comments = self.comments_var.get()
        
        if not period or not rating:
            messagebox.showerror("Error", "Period and Rating are required")
            return
            
        if rating < 1 or rating > 5:
            messagebox.showerror("Error", "Rating must be between 1 and 5")
            return
            
        if self.employee_service.add_performance(emp_id, period, rating, comments):
            messagebox.showinfo("Success", "Performance evaluation added successfully")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to add evaluation.")

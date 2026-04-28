import tkinter as tk
from tkinter import ttk, messagebox
from app.services.employee_service import EmployeeService

class LeaveView(ttk.Frame):
    def __init__(self, parent, user):
        super().__init__(parent)
        self.user = user
        self.employee_service = EmployeeService()
        self.employees = []
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        # Title
        ttk.Label(self, text="Leave Management", style="Title.TLabel").pack(pady=10)

        # Form Frame
        form_frame = ttk.Frame(self)
        form_frame.pack(pady=10, fill=tk.X)

        # Employee
        ttk.Label(form_frame, text="Employee:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.E)
        self.emp_var = tk.StringVar()
        self.emp_cb = ttk.Combobox(form_frame, textvariable=self.emp_var, state="readonly", width=30)
        self.emp_cb.grid(row=0, column=1, padx=5, pady=5)

        # From Date
        ttk.Label(form_frame, text="From Date (YYYY-MM-DD):").grid(row=1, column=0, padx=5, pady=5, sticky=tk.E)
        self.from_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.from_var).grid(row=1, column=1, padx=5, pady=5)

        # To Date
        ttk.Label(form_frame, text="To Date (YYYY-MM-DD):").grid(row=1, column=2, padx=5, pady=5, sticky=tk.E)
        self.to_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.to_var).grid(row=1, column=3, padx=5, pady=5)

        # Reason
        ttk.Label(form_frame, text="Reason:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.E)
        self.reason_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.reason_var, width=50).grid(row=2, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W)

        # Buttons
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=4, pady=10)

        ttk.Button(btn_frame, text="Apply Leave", command=self.apply_leave).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Approve", command=lambda: self.update_status('Approved')).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Reject", command=lambda: self.update_status('Rejected')).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side=tk.LEFT, padx=5)

        # Treeview (Data Grid)
        self.tree = ttk.Treeview(self, columns=("ID", "Employee", "From", "To", "Reason", "Status"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Employee", text="Employee")
        self.tree.heading("From", text="From Date")
        self.tree.heading("To", text="To Date")
        self.tree.heading("Reason", text="Reason")
        self.tree.heading("Status", text="Status")
        
        self.tree.column("ID", width=30)
        
        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)

    def load_data(self):
        # Load Employees
        self.employees = self.employee_service.get_all_employees()
        self.emp_cb['values'] = [e.name for e in self.employees]
        
        # Load Leaves
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        leaves = self.employee_service.get_leaves()
        for leave in leaves:
            # leave tuple: id, employee_id, from_date, to_date, reason, status, employee_name
            self.tree.insert("", tk.END, values=(leave[0], leave[6], leave[2], leave[3], leave[4], leave[5]))

    def on_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, 'values')
            self.selected_id = values[0]
            self.emp_var.set(values[1])
            self.from_var.set(values[2])
            self.to_var.set(values[3])
            self.reason_var.set(values[4])

    def clear_form(self):
        self.emp_var.set("")
        self.from_var.set("")
        self.to_var.set("")
        self.reason_var.set("")
        self.selected_id = None
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def get_selected_emp_id(self):
        emp_name = self.emp_var.get()
        if emp_name:
            emp = next((e for e in self.employees if e.name == emp_name), None)
            if emp:
                return emp.id
        return None

    def apply_leave(self):
        emp_id = self.get_selected_emp_id()
        if not emp_id:
            messagebox.showerror("Error", "Please select an employee")
            return
            
        from_date = self.from_var.get()
        to_date = self.to_var.get()
        reason = self.reason_var.get()
        
        if not from_date or not to_date:
            messagebox.showerror("Error", "Dates are required")
            return
            
        if self.employee_service.apply_leave(emp_id, from_date, to_date, reason):
            messagebox.showinfo("Success", "Leave applied successfully")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to apply leave.")

    def update_status(self, status):
        if not hasattr(self, 'selected_id') or not self.selected_id:
            messagebox.showwarning("Warning", "Please select a leave request")
            return
            
        if self.employee_service.update_leave_status(self.selected_id, status):
            messagebox.showinfo("Success", f"Leave marked as {status}")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to update leave status.")

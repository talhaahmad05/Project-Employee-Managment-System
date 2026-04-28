import tkinter as tk
from tkinter import ttk, messagebox
from app.services.employee_service import EmployeeService
from app.models.employee import Employee

class EmployeeView(ttk.Frame):
    def __init__(self, parent, user):
        super().__init__(parent)
        self.user = user
        self.employee_service = EmployeeService()
        self.departments = []
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        # Title
        ttk.Label(self, text="Employee Management", style="Title.TLabel").pack(pady=10)

        # Form Frame
        form_frame = ttk.Frame(self)
        form_frame.pack(pady=10, fill=tk.X)

        # Name
        ttk.Label(form_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.E)
        self.name_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.name_var).grid(row=0, column=1, padx=5, pady=5)

        # CNIC
        ttk.Label(form_frame, text="CNIC:").grid(row=0, column=2, padx=5, pady=5, sticky=tk.E)
        self.cnic_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.cnic_var).grid(row=0, column=3, padx=5, pady=5)

        # Phone
        ttk.Label(form_frame, text="Phone:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.E)
        self.phone_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.phone_var).grid(row=1, column=1, padx=5, pady=5)

        # Email
        ttk.Label(form_frame, text="Email:").grid(row=1, column=2, padx=5, pady=5, sticky=tk.E)
        self.email_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.email_var).grid(row=1, column=3, padx=5, pady=5)

        # Department
        ttk.Label(form_frame, text="Department:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.E)
        self.dept_var = tk.StringVar()
        self.dept_cb = ttk.Combobox(form_frame, textvariable=self.dept_var, state="readonly")
        self.dept_cb.grid(row=2, column=1, padx=5, pady=5)

        # Designation
        ttk.Label(form_frame, text="Designation:").grid(row=2, column=2, padx=5, pady=5, sticky=tk.E)
        self.desig_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.desig_var).grid(row=2, column=3, padx=5, pady=5)

        # Joining Date
        ttk.Label(form_frame, text="Joining Date (YYYY-MM-DD):").grid(row=3, column=0, padx=5, pady=5, sticky=tk.E)
        self.join_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.join_var).grid(row=3, column=1, padx=5, pady=5)

        # Base Salary
        ttk.Label(form_frame, text="Base Salary:").grid(row=3, column=2, padx=5, pady=5, sticky=tk.E)
        self.salary_var = tk.DoubleVar()
        ttk.Entry(form_frame, textvariable=self.salary_var).grid(row=3, column=3, padx=5, pady=5)

        # Buttons
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=4, column=0, columnspan=4, pady=10)

        ttk.Button(btn_frame, text="Add", command=self.add_emp).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Update", command=self.update_emp).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete", command=self.delete_emp).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side=tk.LEFT, padx=5)

        # Treeview (Data Grid)
        self.tree = ttk.Treeview(self, columns=("ID", "Name", "CNIC", "Dept", "Designation", "Salary"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("CNIC", text="CNIC")
        self.tree.heading("Dept", text="Department")
        self.tree.heading("Designation", text="Designation")
        self.tree.heading("Salary", text="Base Salary")
        
        self.tree.column("ID", width=30)
        
        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)

    def load_data(self):
        # Load Departments for Combobox
        self.departments = self.employee_service.get_all_departments()
        self.dept_cb['values'] = [d.name for d in self.departments]
        
        # Load Employees
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        employees = self.employee_service.get_all_employees()
        self.employee_list = employees # store for reference
        for emp in employees:
            self.tree.insert("", tk.END, values=(emp.id, emp.name, emp.cnic, emp.department_name or 'N/A', emp.designation, emp.salary_base))

    def on_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, 'values')
            self.selected_id = int(values[0])
            
            # Find employee details
            emp = next((e for e in self.employee_list if e.id == self.selected_id), None)
            if emp:
                self.name_var.set(emp.name)
                self.cnic_var.set(emp.cnic)
                self.phone_var.set(emp.phone or '')
                self.email_var.set(emp.email or '')
                self.desig_var.set(emp.designation or '')
                self.join_var.set(emp.joining_date or '')
                self.salary_var.set(emp.salary_base or 0.0)
                
                if emp.department_name:
                    self.dept_var.set(emp.department_name)
                else:
                    self.dept_var.set('')

    def clear_form(self):
        self.name_var.set("")
        self.cnic_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.desig_var.set("")
        self.join_var.set("")
        self.salary_var.set(0.0)
        self.dept_var.set("")
        self.selected_id = None
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def get_selected_dept_id(self):
        dept_name = self.dept_var.get()
        if dept_name:
            dept = next((d for d in self.departments if d.name == dept_name), None)
            if dept:
                return dept.id
        return None

    def add_emp(self):
        name = self.name_var.get()
        cnic = self.cnic_var.get()
        if not name or not cnic:
            messagebox.showerror("Error", "Name and CNIC are required")
            return
            
        dept_id = self.get_selected_dept_id()
        
        emp = Employee(
            id=None, name=name, cnic=cnic, phone=self.phone_var.get(),
            email=self.email_var.get(), department_id=dept_id,
            designation=self.desig_var.get(), joining_date=self.join_var.get() or None,
            salary_base=self.salary_var.get()
        )
            
        if self.employee_service.add_employee(emp):
            messagebox.showinfo("Success", "Employee added successfully")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to add employee. Check constraints (e.g., unique CNIC).")

    def update_emp(self):
        if not hasattr(self, 'selected_id') or not self.selected_id:
            messagebox.showwarning("Warning", "Please select an employee to update")
            return
            
        name = self.name_var.get()
        cnic = self.cnic_var.get()
        if not name or not cnic:
            messagebox.showerror("Error", "Name and CNIC are required")
            return

        dept_id = self.get_selected_dept_id()
        
        emp = Employee(
            id=self.selected_id, name=name, cnic=cnic, phone=self.phone_var.get(),
            email=self.email_var.get(), department_id=dept_id,
            designation=self.desig_var.get(), joining_date=self.join_var.get() or None,
            salary_base=self.salary_var.get()
        )

        if self.employee_service.update_employee(emp):
            messagebox.showinfo("Success", "Employee updated successfully")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to update employee.")

    def delete_emp(self):
        if not hasattr(self, 'selected_id') or not self.selected_id:
            messagebox.showwarning("Warning", "Please select an employee to delete")
            return
            
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this employee? All related data (attendance, payroll) will be deleted."):
            if self.employee_service.delete_employee(self.selected_id):
                messagebox.showinfo("Success", "Employee deleted successfully")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to delete employee.")

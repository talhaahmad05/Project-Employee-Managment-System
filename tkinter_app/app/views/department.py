import tkinter as tk
from tkinter import ttk, messagebox
from app.services.employee_service import EmployeeService

class DepartmentView(ttk.Frame):
    def __init__(self, parent, user):
        super().__init__(parent)
        self.user = user
        self.employee_service = EmployeeService()
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        # Title
        ttk.Label(self, text="Department Management", style="Title.TLabel").pack(pady=10)

        # Form Frame
        form_frame = ttk.Frame(self)
        form_frame.pack(pady=10, fill=tk.X)

        ttk.Label(form_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.E)
        self.name_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.name_var).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Description:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.E)
        self.desc_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.desc_var, width=40).grid(row=1, column=1, padx=5, pady=5)

        # Buttons
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=10)

        ttk.Button(btn_frame, text="Add", command=self.add_dept).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Update", command=self.update_dept).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete", command=self.delete_dept).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side=tk.LEFT, padx=5)

        # Treeview (Data Grid)
        self.tree = ttk.Treeview(self, columns=("ID", "Name", "Description"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Description", text="Description")
        
        self.tree.column("ID", width=50)
        self.tree.column("Name", width=150)
        self.tree.column("Description", width=300)

        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        departments = self.employee_service.get_all_departments()
        for dept in departments:
            self.tree.insert("", tk.END, values=(dept.id, dept.name, dept.description))

    def on_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, 'values')
            self.selected_id = values[0]
            self.name_var.set(values[1])
            self.desc_var.set(values[2] if values[2] != 'None' else '')

    def clear_form(self):
        self.name_var.set("")
        self.desc_var.set("")
        self.selected_id = None
        # Deselect treeview
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def add_dept(self):
        name = self.name_var.get()
        desc = self.desc_var.get()
        if not name:
            messagebox.showerror("Error", "Department name is required")
            return
            
        if self.employee_service.add_department(name, desc):
            messagebox.showinfo("Success", "Department added successfully")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to add department. Name might exist.")

    def update_dept(self):
        if not hasattr(self, 'selected_id') or not self.selected_id:
            messagebox.showwarning("Warning", "Please select a department to update")
            return
            
        name = self.name_var.get()
        desc = self.desc_var.get()
        if not name:
            messagebox.showerror("Error", "Department name is required")
            return

        if self.employee_service.update_department(self.selected_id, name, desc):
            messagebox.showinfo("Success", "Department updated successfully")
            self.clear_form()
            self.load_data()
        else:
            messagebox.showerror("Error", "Failed to update department.")

    def delete_dept(self):
        if not hasattr(self, 'selected_id') or not self.selected_id:
            messagebox.showwarning("Warning", "Please select a department to delete")
            return
            
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this department? Employees assigned to it will have their department set to NULL."):
            if self.employee_service.delete_department(self.selected_id):
                messagebox.showinfo("Success", "Department deleted successfully")
                self.clear_form()
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to delete department.")

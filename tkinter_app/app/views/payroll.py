import tkinter as tk
from tkinter import ttk, messagebox
from app.services.payroll_service import PayrollService

class PayrollView(ttk.Frame):
    def __init__(self, parent, user):
        super().__init__(parent)
        self.user = user
        self.payroll_service = PayrollService()
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        # Title
        ttk.Label(self, text="Payroll Management", style="Title.TLabel").pack(pady=10)

        # Form Frame
        form_frame = ttk.Frame(self)
        form_frame.pack(pady=10, fill=tk.X)

        # Month
        ttk.Label(form_frame, text="Month (1-12):").grid(row=0, column=0, padx=5, pady=5, sticky=tk.E)
        self.month_var = tk.IntVar()
        self.month_var.set(1)
        ttk.Entry(form_frame, textvariable=self.month_var, width=10).grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)

        # Year
        ttk.Label(form_frame, text="Year:").grid(row=0, column=2, padx=5, pady=5, sticky=tk.E)
        self.year_var = tk.IntVar()
        self.year_var.set(2023)
        ttk.Entry(form_frame, textvariable=self.year_var, width=15).grid(row=0, column=3, padx=5, pady=5, sticky=tk.W)

        # Buttons
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=1, column=0, columnspan=4, pady=10)

        ttk.Button(btn_frame, text="Generate/Recalculate Payroll", command=self.generate_payroll).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Filter History", command=self.load_data).pack(side=tk.LEFT, padx=5)

        # Treeview (Data Grid)
        self.tree = ttk.Treeview(self, columns=("ID", "Employee", "Month", "Year", "Base Salary", "Deductions", "Net Salary"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Employee", text="Employee")
        self.tree.heading("Month", text="Month")
        self.tree.heading("Year", text="Year")
        self.tree.heading("Base Salary", text="Base Salary")
        self.tree.heading("Deductions", text="Deductions")
        self.tree.heading("Net Salary", text="Net Salary")
        
        self.tree.column("ID", width=30)
        self.tree.column("Month", width=50)
        self.tree.column("Year", width=50)
        
        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        month = self.month_var.get()
        year = self.year_var.get()
        
        if month == 0 or year == 0:
            month = None
            year = None
            
        payroll_records = self.payroll_service.get_payroll_history(month=month, year=year)
        
        for record in payroll_records:
            # record: p.id, p.employee_id, e.name, p.month, p.year, p.base_salary, p.deductions, p.net_salary
            self.tree.insert("", tk.END, values=(record[0], record[2], record[3], record[4], record[5], record[6], record[7]))

    def generate_payroll(self):
        month = self.month_var.get()
        year = self.year_var.get()
        
        if month < 1 or month > 12:
            messagebox.showerror("Error", "Month must be between 1 and 12")
            return
            
        if year < 2000:
            messagebox.showerror("Error", "Please enter a valid year")
            return
            
        if messagebox.askyesno("Confirm", f"Generate payroll for {month}/{year}? This will overwrite existing calculations for this month."):
            results = self.payroll_service.generate_payroll(month, year)
            if results:
                messagebox.showinfo("Success", f"Payroll generated for {len(results)} employees.")
                self.load_data()
            else:
                messagebox.showwarning("Warning", "No employees found or calculation failed.")

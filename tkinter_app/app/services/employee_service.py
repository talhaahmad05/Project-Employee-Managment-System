from app.utils.db import DatabaseHelper
from app.models.employee import Employee
from app.models.department import Department

class EmployeeService:
    def __init__(self):
        self.db = DatabaseHelper()

    # --- Department Operations ---
    
    def get_all_departments(self):
        query = "SELECT id, name, description FROM departments"
        rows = self.db.execute_query(query, fetch=True)
        if rows:
            return [Department.from_db_row(row) for row in rows]
        return []

    def get_department_by_id(self, dept_id):
        query = "SELECT id, name, description FROM departments WHERE id = ?"
        row = self.db.execute_query(query, (dept_id,), fetch=True, fetch_one=True)
        return Department.from_db_row(row) if row else None

    def add_department(self, name, description):
        query = "INSERT INTO departments (name, description) VALUES (?, ?)"
        return self.db.execute_query(query, (name, description))

    def update_department(self, dept_id, name, description):
        query = "UPDATE departments SET name = ?, description = ? WHERE id = ?"
        return self.db.execute_query(query, (name, description, dept_id))

    def delete_department(self, dept_id):
        query = "DELETE FROM departments WHERE id = ?"
        return self.db.execute_query(query, (dept_id,))

    # --- Employee Operations ---

    def get_all_employees(self):
        query = """
            SELECT e.id, e.name, e.cnic, e.phone, e.email, e.department_id, 
                   e.designation, e.joining_date, e.salary_base, d.name as department_name
            FROM employees e
            LEFT JOIN departments d ON e.department_id = d.id
        """
        rows = self.db.execute_query(query, fetch=True)
        if rows:
            return [Employee.from_db_row(row) for row in rows]
        return []

    def get_employee_by_id(self, emp_id):
        query = """
            SELECT e.id, e.name, e.cnic, e.phone, e.email, e.department_id, 
                   e.designation, e.joining_date, e.salary_base, d.name as department_name
            FROM employees e
            LEFT JOIN departments d ON e.department_id = d.id
            WHERE e.id = ?
        """
        row = self.db.execute_query(query, (emp_id,), fetch=True, fetch_one=True)
        return Employee.from_db_row(row) if row else None

    def add_employee(self, employee):
        query = """
            INSERT INTO employees (name, cnic, phone, email, department_id, designation, joining_date, salary_base)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (employee.name, employee.cnic, employee.phone, employee.email, 
                  employee.department_id, employee.designation, employee.joining_date, employee.salary_base)
        return self.db.execute_query(query, params)

    def update_employee(self, employee):
        query = """
            UPDATE employees
            SET name = ?, cnic = ?, phone = ?, email = ?, department_id = ?, 
                designation = ?, joining_date = ?, salary_base = ?
            WHERE id = ?
        """
        params = (employee.name, employee.cnic, employee.phone, employee.email, 
                  employee.department_id, employee.designation, employee.joining_date, employee.salary_base, employee.id)
        return self.db.execute_query(query, params)

    def delete_employee(self, emp_id):
        query = "DELETE FROM employees WHERE id = ?"
        return self.db.execute_query(query, (emp_id,))

    # --- Attendance Operations ---

    def get_attendance(self, emp_id=None, date=None):
        query = "SELECT id, employee_id, date, status FROM attendance WHERE 1=1"
        params = []
        if emp_id:
            query += " AND employee_id = ?"
            params.append(emp_id)
        if date:
            query += " AND date = ?"
            params.append(date)
            
        return self.db.execute_query(query, params, fetch=True) or []

    def mark_attendance(self, employee_id, date, status):
        # Check if already exists
        check_query = "SELECT id FROM attendance WHERE employee_id = ? AND date = ?"
        existing = self.db.execute_query(check_query, (employee_id, date), fetch=True, fetch_one=True)
        
        if existing:
            update_query = "UPDATE attendance SET status = ? WHERE id = ?"
            return self.db.execute_query(update_query, (status, existing[0]))
        else:
            insert_query = "INSERT INTO attendance (employee_id, date, status) VALUES (?, ?, ?)"
            return self.db.execute_query(insert_query, (employee_id, date, status))

    # --- Leave Operations ---

    def apply_leave(self, employee_id, from_date, to_date, reason):
        query = "INSERT INTO leaves (employee_id, from_date, to_date, reason) VALUES (?, ?, ?, ?)"
        return self.db.execute_query(query, (employee_id, from_date, to_date, reason))

    def update_leave_status(self, leave_id, status):
        query = "UPDATE leaves SET status = ? WHERE id = ?"
        return self.db.execute_query(query, (status, leave_id))

    def get_leaves(self, employee_id=None):
        query = """
            SELECT l.id, l.employee_id, l.from_date, l.to_date, l.reason, l.status, e.name
            FROM leaves l
            JOIN employees e ON l.employee_id = e.id
        """
        params = []
        if employee_id:
            query += " WHERE l.employee_id = ?"
            params.append(employee_id)
            
        return self.db.execute_query(query, params, fetch=True) or []

    # --- Performance Operations ---

    def add_performance(self, employee_id, period, rating, comments):
        query = "INSERT INTO performance (employee_id, period, rating, comments) VALUES (?, ?, ?, ?)"
        return self.db.execute_query(query, (employee_id, period, rating, comments))

    def get_performance(self, employee_id=None):
        query = """
            SELECT p.id, p.employee_id, p.period, p.rating, p.comments, e.name
            FROM performance p
            JOIN employees e ON p.employee_id = e.id
        """
        params = []
        if employee_id:
            query += " WHERE p.employee_id = ?"
            params.append(employee_id)
            
        return self.db.execute_query(query, params, fetch=True) or []

from app.utils.db import DatabaseHelper
from app.services.employee_service import EmployeeService

class PayrollService:
    def __init__(self):
        self.db = DatabaseHelper()
        self.employee_service = EmployeeService()

    def generate_payroll(self, month, year):
        """
        Calculates payroll for all employees for a given month and year.
        Deducts a flat amount for each 'Absent' or 'Late'.
        """
        employees = self.employee_service.get_all_employees()
        results = []
        for emp in employees:
            # Get attendance for the month
            # Note: T-SQL specific MONTH and YEAR functions
            query = "SELECT status FROM attendance WHERE employee_id = ? AND MONTH(date) = ? AND YEAR(date) = ?"
            attendance_records = self.db.execute_query(query, (emp.id, month, year), fetch=True)
            
            absent_count = 0
            late_count = 0
            
            if attendance_records:
                for record in attendance_records:
                    if record[0] == 'Absent':
                        absent_count += 1
                    elif record[0] == 'Late':
                        late_count += 1
            
            # Simple deduction logic: 
            # 1 Absent = 1 day salary deduction (assuming 30 days)
            # 3 Lates = 1 Absent
            daily_rate = float(emp.salary_base) / 30.0
            total_absents_effective = absent_count + (late_count // 3)
            deductions = total_absents_effective * daily_rate
            net_salary = float(emp.salary_base) - deductions
            
            # Save payroll
            save_query = """
                INSERT INTO payroll (employee_id, month, year, base_salary, deductions, net_salary)
                VALUES (?, ?, ?, ?, ?, ?)
            """
            
            # Delete if already exists to allow recalculation
            del_query = "DELETE FROM payroll WHERE employee_id = ? AND month = ? AND year = ?"
            self.db.execute_query(del_query, (emp.id, month, year))
            
            self.db.execute_query(save_query, (emp.id, month, year, float(emp.salary_base), deductions, net_salary))
            
            results.append({
                'employee_name': emp.name,
                'base_salary': float(emp.salary_base),
                'deductions': deductions,
                'net_salary': net_salary
            })
            
        return results

    def get_payroll_history(self, month=None, year=None):
        query = """
            SELECT p.id, p.employee_id, e.name, p.month, p.year, p.base_salary, p.deductions, p.net_salary
            FROM payroll p
            JOIN employees e ON p.employee_id = e.id
            WHERE 1=1
        """
        params = []
        if month:
            query += " AND p.month = ?"
            params.append(month)
        if year:
            query += " AND p.year = ?"
            params.append(year)
            
        return self.db.execute_query(query, params, fetch=True) or []

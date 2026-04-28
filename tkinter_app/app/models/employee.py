class Employee:
    def __init__(self, id, name, cnic, phone, email, department_id, designation, joining_date, salary_base, department_name=None):
        self.id = id
        self.name = name
        self.cnic = cnic
        self.phone = phone
        self.email = email
        self.department_id = department_id
        self.designation = designation
        self.joining_date = joining_date
        self.salary_base = salary_base
        self.department_name = department_name # Useful for displaying in views
        
    @classmethod
    def from_db_row(cls, row):
        if not row:
            return None
        # Assuming the query joins with departments to get the name at index 9
        dept_name = row[9] if len(row) > 9 else None
        return cls(
            id=row[0],
            name=row[1],
            cnic=row[2],
            phone=row[3],
            email=row[4],
            department_id=row[5],
            designation=row[6],
            joining_date=row[7],
            salary_base=row[8],
            department_name=dept_name
        )

import unittest
from unittest.mock import patch, MagicMock
from app.services.employee_service import EmployeeService
from app.models.employee import Employee
from app.models.department import Department

class TestEmployeeService(unittest.TestCase):
    @patch('app.services.employee_service.DatabaseHelper')
    def test_get_all_departments(self, MockDB):
        mock_db_instance = MockDB.return_value
        mock_db_instance.execute_query.return_value = [
            (1, 'IT', 'IT Department'),
            (2, 'HR', 'HR Department')
        ]
        
        service = EmployeeService()
        departments = service.get_all_departments()
        
        self.assertEqual(len(departments), 2)
        self.assertEqual(departments[0].name, 'IT')
        self.assertEqual(departments[1].name, 'HR')

    @patch('app.services.employee_service.DatabaseHelper')
    def test_add_department(self, MockDB):
        mock_db_instance = MockDB.return_value
        mock_db_instance.execute_query.return_value = True
        
        service = EmployeeService()
        result = service.add_department('Sales', 'Sales Dept')
        
        self.assertTrue(result)
        mock_db_instance.execute_query.assert_called_with(
            "INSERT INTO departments (name, description) VALUES (?, ?)", 
            ('Sales', 'Sales Dept')
        )

if __name__ == '__main__':
    unittest.main()

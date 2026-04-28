import unittest
import tkinter as tk
from unittest.mock import MagicMock
from app.views.dashboard import DashboardView
from app.models.user import User

class TestDashboardView(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.user = User(1, 'admin', 'Admin')
        self.mock_logout = MagicMock()
        
    def tearDown(self):
        self.root.destroy()

    def test_dashboard_initialization(self):
        # Just test if it initializes without errors
        view = DashboardView(self.root, self.user, self.mock_logout)
        
        # Verify nav buttons are created
        self.assertIn("Employees", view.nav_buttons)
        self.assertIn("Departments", view.nav_buttons)
        
        # Verify frames are registered
        self.assertIn("EmployeeView", view.frames)
        self.assertIn("DepartmentView", view.frames)

if __name__ == '__main__':
    unittest.main()

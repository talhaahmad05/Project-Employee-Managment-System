import unittest
from unittest.mock import patch, MagicMock
import tkinter as tk
from app.views.login import LoginView
from app.models.user import User

class TestLoginView(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.mock_on_success = MagicMock()
        
    def tearDown(self):
        self.root.destroy()

    @patch('app.views.login.AuthService')
    @patch('app.views.login.messagebox')
    def test_handle_login_empty(self, mock_messagebox, MockAuthService):
        view = LoginView(self.root, self.mock_on_success)
        view.username_var.set("")
        view.password_var.set("")
        
        view.handle_login()
        
        mock_messagebox.showerror.assert_called_with("Error", "Please enter both username and password")
        self.mock_on_success.assert_not_called()

    @patch('app.views.login.AuthService')
    def test_handle_login_success(self, MockAuthService):
        mock_auth_instance = MockAuthService.return_value
        mock_user = User(1, 'admin', 'Admin')
        mock_auth_instance.login.return_value = mock_user
        
        view = LoginView(self.root, self.mock_on_success)
        view.username_var.set("admin")
        view.password_var.set("admin123")
        
        view.handle_login()
        
        mock_auth_instance.login.assert_called_with("admin", "admin123")
        self.mock_on_success.assert_called_with(mock_user)

if __name__ == '__main__':
    unittest.main()

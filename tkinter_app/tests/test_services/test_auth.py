import unittest
from unittest.mock import patch, MagicMock
from app.services.auth import AuthService
from app.models.user import User

class TestAuthService(unittest.TestCase):
    @patch('app.services.auth.DatabaseHelper')
    def test_login_success(self, MockDB):
        # Arrange
        mock_db_instance = MockDB.return_value
        # Mock fetch_one to return a valid row
        mock_db_instance.execute_query.return_value = (1, 'admin', 'admin123', 'Admin')
        
        service = AuthService()
        
        # Act
        user = service.login('admin', 'admin123')
        
        # Assert
        self.assertIsNotNone(user)
        self.assertEqual(user.username, 'admin')
        self.assertEqual(user.role, 'Admin')
        mock_db_instance.execute_query.assert_called_once()

    @patch('app.services.auth.DatabaseHelper')
    def test_login_failure(self, MockDB):
        # Arrange
        mock_db_instance = MockDB.return_value
        # Mock fetch_one to return None
        mock_db_instance.execute_query.return_value = None
        
        service = AuthService()
        
        # Act
        user = service.login('admin', 'wrongpass')
        
        # Assert
        self.assertIsNone(user)
        mock_db_instance.execute_query.assert_called_once()

if __name__ == '__main__':
    unittest.main()

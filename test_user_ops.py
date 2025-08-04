import unittest  # Python's built-in unit testing framework
from unittest.mock import patch  # Used to mock inputs (like input())
import user_ops  # Import the module you're testing

class TestUserOps(unittest.TestCase):  # Create a test class that inherits from unittest.TestCase

    # Decorator that replaces `input()` calls in the tested function
    # side_effect means each call to input() returns next value in the list
    @patch('builtins.input', side_effect=['john', 'admin', 'no'])
    def test_add_user_success(self, mock_input):
        # Arrange
        users = []  # Start with an empty user list

        # Act
        user_ops.add_user(users)  # This will call input() three times:
                                  # 1. 'john' -> username
                                  # 2. 'admin' -> role
                                  # 3. 'no' -> stop adding another user

        # Assert
        self.assertEqual(len(users), 1)  # Check that one user was added
        self.assertEqual(users[0]['username'], 'john')  # Check username
        self.assertEqual(users[0]['role'], 'admin')  # Check role

# This allows you to run the test file directly with `python test_user_ops.py`
if __name__ == '__main__':
    unittest.main()

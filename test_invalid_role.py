import unittest
import user_ops  # Import the module you're testing
from unittest.mock import patch  # Used to mock inputs (like input())

class TestInvalidRole(unittest.TestCase):

    @patch('builtins.input', side_effect=[
        'john', 'invalid_role', 'yes', # First attempt with invalid role
        'john', 'admin', 'no'  # Second attempt with valid role
    ])
    def test_add_user_invalid_role_then_valid(self, mock_input):
        users = []
        user_ops.add_user(users)
        self.assertEqual(len(users), 1)
        self.assertEqual(users[0]['username'], 'john')
        self.assertEqual(users[0]['role'], 'admin')

        
# This allows you to run the test file directly with `python test_user_ops.py`
if __name__ == '__main__':
    unittest.main()

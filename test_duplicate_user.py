import unittest
from unittest.mock import patch
import user_ops

class TestDuplicateUser(unittest.TestCase):

    @patch('builtins.input', side_effect=[
        'john', 'admin', 'yes',  # First user
        'john', 'admin', 'no',   # Duplicate attempt
        'no'                     # Exit after duplicate
    ])
    def test_add_duplicate_user(self, mock_input):
        users = []
        user_ops.add_user(users)
        self.assertEqual(len(users), 1)
        self.assertEqual(users[0]['username'], 'john')
        self.assertEqual(users[0]['role'], 'admin')
        # No second user should be added
        self.assertEqual(len(users), 1)

if __name__ == '__main__':
    unittest.main()

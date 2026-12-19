import unittest
from unittest.mock import patch
from io import StringIO
from addition import add_user_numbers

class TestAddition(unittest.TestCase):

    @patch('builtins.input', side_effect=['5', '10'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_positive_numbers(self, mock_stdout, mock_input):
        add_user_numbers()
        self.assertEqual(mock_stdout.getvalue().strip(), "The sum is: 15.0")

    @patch('builtins.input', side_effect=['-4.5', '2.5'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_negative_and_decimal(self, mock_stdout, mock_input):
        add_user_numbers()
        self.assertEqual(mock_stdout.getvalue().strip(), "The sum is: -2.0")

    @patch('builtins.input', side_effect=['abc', '5'])
    def test_invalid_input(self, mock_input):
        with self.assertRaises(ValueError):
            add_user_numbers()

if __name__ == '__main__':
    unittest.main()


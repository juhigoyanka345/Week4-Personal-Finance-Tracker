# tests/test_expense.py

import unittest
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from finance_tracker.expense import Expense


class TestExpense(unittest.TestCase):

    def test_valid_expense(self):
        e = Expense(150.0, "Food", "Lunch at cafe")
        self.assertEqual(e.amount, 150.0)
        self.assertEqual(e.category, "Food")
        self.assertEqual(e.description, "Lunch at cafe")

    def test_invalid_amount_negative(self):
        with self.assertRaises(ValueError):
            Expense(-50, "Food", "Test")

    def test_invalid_amount_zero(self):
        with self.assertRaises(ValueError):
            Expense(0, "Food", "Test")

    def test_invalid_category(self):
        with self.assertRaises(ValueError):
            Expense(100, "InvalidCat", "Test")

    def test_empty_description(self):
        with self.assertRaises(ValueError):
            Expense(100, "Food", "")

    def test_to_dict(self):
        e = Expense(200, "Transport", "Bus fare", "2024-01-15")
        d = e.to_dict()
        self.assertEqual(d["amount"], 200)
        self.assertEqual(d["category"], "Transport")
        self.assertEqual(d["date"], "2024-01-15")

    def test_from_dict(self):
        data = {"amount": 500, "category": "Bills", "description": "Electricity",
                "date": "2024-01-10", "expense_id": "abc12345"}
        e = Expense.from_dict(data)
        self.assertEqual(e.amount, 500)
        self.assertEqual(e.expense_id, "abc12345")


if __name__ == "__main__":
    unittest.main()

# tests/test_reports.py

import unittest, sys, os, io
from datetime import datetime
from contextlib import redirect_stdout
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from finance_tracker.expense import Expense
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.reports import Reports


class TestReports(unittest.TestCase):

    def setUp(self):
        self.manager = ExpenseManager()
        today = datetime.now().strftime("%Y-%m-%d")
        self.manager.add_expense(Expense(500, "Food", "Groceries", today))
        self.manager.add_expense(Expense(200, "Transport", "Auto fare", today))
        self.manager.add_expense(Expense(1000, "Bills", "Electricity", today))
        self.reports = Reports(self.manager)

    def test_category_totals(self):
        totals = self.manager.get_category_totals()
        self.assertIn("Food", totals)
        self.assertEqual(totals["Food"], 500)

    def test_total_amount(self):
        self.assertEqual(self.manager.get_total(), 1700)

    def test_statistics(self):
        stats = self.manager.get_statistics()
        self.assertEqual(stats["total_expenses"], 3)
        self.assertEqual(stats["total_amount"], 1700)
        self.assertAlmostEqual(stats["average_expense"], 1700 / 3, places=2)

    def test_monthly_report_output(self):
        buf = io.StringIO()
        now = datetime.now()
        with redirect_stdout(buf):
            self.reports.monthly_report(now.year, now.month)
        output = buf.getvalue()
        self.assertIn("MONTHLY REPORT", output)
        self.assertIn("Food", output)


if __name__ == "__main__":
    unittest.main()

# tests/test_file_handler.py

import unittest
import os, sys, tempfile, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from finance_tracker.expense import Expense
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.file_handler import FileHandler


class TestFileHandler(unittest.TestCase):

    def setUp(self):
        # Use a temporary directory so tests don't touch real data
        self.test_dir = tempfile.mkdtemp()
        self.fh = FileHandler()
        self.fh.DATA_DIR = self.test_dir
        self.fh.BACKUP_DIR = os.path.join(self.test_dir, "backup")
        self.fh.EXPORT_DIR = os.path.join(self.test_dir, "exports")
        self.fh.JSON_FILE = os.path.join(self.test_dir, "expenses.json")
        self.fh._ensure_directories()

        self.manager = ExpenseManager()
        self.manager.add_expense(Expense(300, "Food", "Dinner"))
        self.manager.add_expense(Expense(1500, "Bills", "Internet"))

    def tearDown(self):
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_save_and_load(self):
        self.fh.save_to_json(self.manager)
        new_mgr = ExpenseManager()
        result = self.fh.load_from_json(new_mgr)
        self.assertTrue(result)
        self.assertEqual(len(new_mgr.expenses), 2)

    def test_export_csv(self):
        path = self.fh.export_to_csv(self.manager)
        self.assertTrue(os.path.exists(path))

    def test_backup_and_list(self):
        self.fh.save_to_json(self.manager)
        backup_path = self.fh.create_backup()
        self.assertTrue(os.path.exists(backup_path))
        backups = self.fh.list_backups()
        self.assertGreater(len(backups), 0)

    def test_load_missing_file(self):
        mgr = ExpenseManager()
        result = self.fh.load_from_json(mgr)
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()

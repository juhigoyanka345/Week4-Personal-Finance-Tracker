# file_handler.py - Handles all file I/O operations

import json
import csv
import os
import shutil
from datetime import datetime


class FileHandler:
    """Manages reading, writing, backup, and export of expense data."""

    DATA_DIR = "data"
    BACKUP_DIR = os.path.join("data", "backup")
    EXPORT_DIR = os.path.join("data", "exports")
    JSON_FILE = os.path.join("data", "expenses.json")

    def __init__(self):
        self._ensure_directories()

    def _ensure_directories(self):
        for directory in [self.DATA_DIR, self.BACKUP_DIR, self.EXPORT_DIR]:
            os.makedirs(directory, exist_ok=True)

    # ── JSON ──────────────────────────────────────────────────────────────────

    def save_to_json(self, manager) -> bool:
        try:
            payload = {
                "last_updated": datetime.now().isoformat(),
                "expenses": manager.to_dict_list(),
                "budgets": manager.budgets
            }
            with open(self.JSON_FILE, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=4, ensure_ascii=False)
            return True
        except (OSError, IOError) as e:
            print(f"  [ERROR] Could not save data: {e}")
            return False

    def load_from_json(self, manager) -> bool:
        if not os.path.exists(self.JSON_FILE):
            return False
        try:
            with open(self.JSON_FILE, "r", encoding="utf-8") as f:
                payload = json.load(f)
            manager.load_from_dict_list(payload.get("expenses", []))
            manager.budgets = payload.get("budgets", {})
            return True
        except (json.JSONDecodeError, KeyError, OSError) as e:
            print(f"  [ERROR] Could not load data: {e}")
            return False

    # ── CSV ───────────────────────────────────────────────────────────────────

    def export_to_csv(self, manager) -> str:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(self.EXPORT_DIR, f"expenses_{timestamp}.csv")
        try:
            with open(filepath, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Date", "Category", "Amount", "Description"])
                for exp in manager.get_all():
                    writer.writerow([exp.expense_id, exp.date, exp.category,
                                     exp.amount, exp.description])
            return filepath
        except (OSError, IOError) as e:
            print(f"  [ERROR] CSV export failed: {e}")
            return ""

    def import_from_csv(self, filepath: str, manager) -> tuple:
        imported, errors = 0, []
        if not os.path.exists(filepath):
            return 0, [f"File not found: {filepath}"]
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row_num, row in enumerate(reader, start=2):
                    try:
                        from .expense import Expense
                        exp = Expense(
                            amount=row["Amount"],
                            category=row["Category"],
                            description=row["Description"],
                            date=row.get("Date")
                        )
                        manager.add_expense(exp)
                        imported += 1
                    except (ValueError, KeyError) as e:
                        errors.append(f"Row {row_num}: {e}")
        except (OSError, IOError) as e:
            errors.append(f"File error: {e}")
        return imported, errors

    # ── Backup ────────────────────────────────────────────────────────────────

    def create_backup(self) -> str:
        if not os.path.exists(self.JSON_FILE):
            return ""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = os.path.join(self.BACKUP_DIR, f"expenses_backup_{timestamp}.json")
        try:
            shutil.copy2(self.JSON_FILE, backup_path)
            return backup_path
        except (OSError, IOError) as e:
            print(f"  [ERROR] Backup failed: {e}")
            return ""

    def list_backups(self) -> list:
        if not os.path.exists(self.BACKUP_DIR):
            return []
        files = [f for f in os.listdir(self.BACKUP_DIR) if f.endswith(".json")]
        return sorted(files, reverse=True)

    def restore_backup(self, filename: str, manager) -> bool:
        path = os.path.join(self.BACKUP_DIR, filename)
        if not os.path.exists(path):
            print(f"  [ERROR] Backup file not found: {filename}")
            return False
        try:
            shutil.copy2(path, self.JSON_FILE)
            return self.load_from_json(manager)
        except (OSError, IOError) as e:
            print(f"  [ERROR] Restore failed: {e}")
            return False

# main.py - Main application entry point

from .expense import Expense
from .expense_manager import ExpenseManager
from .file_handler import FileHandler
from .reports import Reports
from .utils import Utils
from datetime import datetime


class FinanceTracker:
    """Main controller for the Personal Finance Tracker application."""

    def __init__(self):
        self.manager = ExpenseManager()
        self.file_handler = FileHandler()
        self._load_data()

    # ── Startup / Shutdown ────────────────────────────────────────────────────

    def _load_data(self):
        if self.file_handler.load_from_json(self.manager):
            count = len(self.manager.expenses)
            print(f"  ✔ Loaded {count} expense(s) from file.")
        else:
            print("  ℹ  No existing data found. Starting fresh.")

    def _save_data(self):
        if self.file_handler.save_to_json(self.manager):
            print("  ✔ Data saved.")
        else:
            print("  ✘ Failed to save data.")

    # ── Menu ──────────────────────────────────────────────────────────────────

    def run(self):
        print("\n" + "=" * 60)
        print("        💰  PERSONAL FINANCE TRACKER  💰")
        print("=" * 60)

        menu = {
            "1": ("Add New Expense",        self.add_expense),
            "2": ("View All Expenses",       self.view_expenses),
            "3": ("Search / Filter",         self.search_expenses),
            "4": ("Monthly Report",          self.monthly_report),
            "5": ("Category Breakdown",      self.category_breakdown),
            "6": ("Set / Update Budget",     self.set_budget),
            "7": ("Export Data to CSV",      self.export_data),
            "8": ("View Statistics",         self.view_statistics),
            "9": ("Backup / Restore Data",   self.backup_restore),
            "0": ("Exit",                    None),
        }

        while True:
            print("\n" + "─" * 40)
            print("  MAIN MENU")
            print("─" * 40)
            for key, (label, _) in menu.items():
                print(f"  {key}. {label}")
            print("─" * 40)

            choice = input("\n  Enter your choice (0-9): ").strip()

            if choice == "0":
                self._save_data()
                print("\n" + "=" * 60)
                print("  Thank you for using Personal Finance Tracker! 👋")
                print("=" * 60 + "\n")
                break
            elif choice in menu:
                menu[choice][1]()
            else:
                print("  ⚠  Invalid choice. Please enter 0–9.")

    # ── 1. Add Expense ────────────────────────────────────────────────────────

    def add_expense(self):
        Utils.header("ADD NEW EXPENSE")
        try:
            amount = Utils.get_valid_float("  Amount (₹): ")
            category = Utils.get_valid_category()
            description = input("  Description: ").strip()
            if not description:
                print("  Description cannot be empty.")
                return
            date = Utils.get_valid_date("  Date (YYYY-MM-DD) [Enter = today]: ")

            expense = Expense(amount, category, description, date)
            self.manager.add_expense(expense)
            self._save_data()
            print(f"\n  ✔ Expense added: {expense}")
        except ValueError as e:
            print(f"  ✘ Error: {e}")

    # ── 2. View All Expenses ──────────────────────────────────────────────────

    def view_expenses(self):
        Utils.header("ALL EXPENSES")
        expenses = self.manager.get_all()
        if not expenses:
            print("  No expenses recorded yet.")
            return
        print(f"  {'DATE':<12} {'CATEGORY':<15} {'AMOUNT':>8}  DESCRIPTION")
        Utils.divider()
        for exp in expenses:
            print(f"  {exp}")
        Utils.divider()
        print(f"  Total: ₹{self.manager.get_total():,.2f}  ({len(expenses)} transactions)")

    # ── 3. Search Expenses ────────────────────────────────────────────────────

    def search_expenses(self):
        Utils.header("SEARCH / FILTER EXPENSES")
        print("  (Leave blank to skip a filter)")
        keyword = input("  Keyword: ").strip()
        print("\n  Filter by category? (Enter number or press Enter to skip)")
        cats = ["(Skip)"] + Expense.VALID_CATEGORIES
        for i, c in enumerate(cats):
            print(f"    {i}. {c}")
        cat_choice = input("  Category: ").strip()
        category = cats[int(cat_choice)] if cat_choice.isdigit() and 0 < int(cat_choice) < len(cats) else None

        start = Utils.get_valid_date("  Start date (YYYY-MM-DD) [Enter to skip]: ") if input("  Filter by date range? (y/n): ").lower() == "y" else None
        end = Utils.get_valid_date("  End date (YYYY-MM-DD): ") if start else None

        results = self.manager.search(keyword, category, start, end)
        print(f"\n  Found {len(results)} result(s):")
        Utils.divider()
        for exp in results:
            print(f"  {exp}")
        if results:
            Utils.divider()
            print(f"  Subtotal: ₹{self.manager.get_total(results):,.2f}")

    # ── 4. Monthly Report ─────────────────────────────────────────────────────

    def monthly_report(self):
        year, month = Utils.get_valid_month_year()
        Reports(self.manager).monthly_report(year, month)

    # ── 5. Category Breakdown ─────────────────────────────────────────────────

    def category_breakdown(self):
        Reports(self.manager).category_breakdown()

    # ── 6. Set Budget ─────────────────────────────────────────────────────────

    def set_budget(self):
        Utils.header("SET / UPDATE BUDGET")
        Reports(self.manager).budget_status()
        print("\n  Set budget for which category?")
        category = Utils.get_valid_category()
        amount = Utils.get_valid_float(f"  Monthly budget for {category} (₹): ")
        self.manager.set_budget(category, amount)
        self._save_data()
        print(f"  ✔ Budget for {category} set to ₹{amount:,.2f}")

    # ── 7. Export CSV ─────────────────────────────────────────────────────────

    def export_data(self):
        Utils.header("EXPORT DATA TO CSV")
        path = self.file_handler.export_to_csv(self.manager)
        if path:
            print(f"  ✔ Exported to: {path}")
        else:
            print("  ✘ Export failed.")

        print("\n  Import from CSV? (y/n): ", end="")
        if input().lower() == "y":
            filepath = input("  Enter CSV file path: ").strip()
            imported, errors = self.file_handler.import_from_csv(filepath, self.manager)
            print(f"  ✔ Imported {imported} expense(s).")
            for err in errors:
                print(f"  ⚠  {err}")
            if imported:
                self._save_data()

    # ── 8. Statistics ─────────────────────────────────────────────────────────

    def view_statistics(self):
        Reports(self.manager).statistics()

    # ── 9. Backup / Restore ───────────────────────────────────────────────────

    def backup_restore(self):
        Utils.header("BACKUP / RESTORE DATA")
        print("  1. Create backup")
        print("  2. Restore from backup")
        print("  3. List backups")
        choice = input("\n  Choose (1/2/3): ").strip()

        if choice == "1":
            path = self.file_handler.create_backup()
            print(f"  ✔ Backup saved: {path}" if path else "  ✘ Backup failed (no data file found).")

        elif choice == "2":
            backups = self.file_handler.list_backups()
            if not backups:
                print("  No backups available.")
                return
            print("\n  Available backups:")
            for i, b in enumerate(backups, 1):
                print(f"    {i}. {b}")
            try:
                idx = int(input("  Select backup number: ").strip()) - 1
                if 0 <= idx < len(backups):
                    if Utils.confirm(f"  Restore '{backups[idx]}'? This will overwrite current data. (y/n): "):
                        if self.file_handler.restore_backup(backups[idx], self.manager):
                            print("  ✔ Data restored successfully.")
                        else:
                            print("  ✘ Restore failed.")
                else:
                    print("  Invalid selection.")
            except ValueError:
                print("  Invalid input.")

        elif choice == "3":
            backups = self.file_handler.list_backups()
            if backups:
                for b in backups:
                    print(f"  • {b}")
            else:
                print("  No backups found.")

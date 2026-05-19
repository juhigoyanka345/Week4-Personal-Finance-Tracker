# utils.py - Utility/helper functions

from datetime import datetime
from .expense import Expense


class Utils:
    """Reusable helper methods for input validation and display."""

    @staticmethod
    def get_valid_float(prompt: str, min_val: float = 0.01) -> float:
        while True:
            try:
                value = float(input(prompt).strip())
                if value < min_val:
                    print(f"  Value must be at least {min_val}. Try again.")
                    continue
                return round(value, 2)
            except ValueError:
                print("  Invalid number. Please enter digits only.")

    @staticmethod
    def get_valid_date(prompt: str) -> str:
        while True:
            raw = input(prompt).strip()
            if not raw:
                return datetime.now().strftime("%Y-%m-%d")
            try:
                datetime.strptime(raw, "%Y-%m-%d")
                return raw
            except ValueError:
                print("  Invalid date format. Use YYYY-MM-DD or press Enter for today.")

    @staticmethod
    def get_valid_category(prompt: str = "  Select category: ") -> str:
        categories = Expense.VALID_CATEGORIES
        print("\n  Categories:")
        for i, cat in enumerate(categories, 1):
            print(f"    {i}. {cat}")
        while True:
            try:
                choice = int(input(prompt).strip())
                if 1 <= choice <= len(categories):
                    return categories[choice - 1]
                print(f"  Enter a number between 1 and {len(categories)}.")
            except ValueError:
                print("  Please enter a valid number.")

    @staticmethod
    def get_valid_month_year() -> tuple:
        now = datetime.now()
        raw = input(f"  Enter month (MM/YYYY) or press Enter for {now.strftime('%m/%Y')}: ").strip()
        if not raw:
            return now.year, now.month
        try:
            dt = datetime.strptime(raw, "%m/%Y")
            return dt.year, dt.month
        except ValueError:
            print("  Invalid format. Using current month.")
            return now.year, now.month

    @staticmethod
    def confirm(prompt: str = "  Are you sure? (y/n): ") -> bool:
        return input(prompt).strip().lower() in ("y", "yes")

    @staticmethod
    def divider(char="─", width=60):
        print("  " + char * width)

    @staticmethod
    def header(title: str):
        print("\n" + "=" * 60)
        print(f"  {title}")
        print("=" * 60)

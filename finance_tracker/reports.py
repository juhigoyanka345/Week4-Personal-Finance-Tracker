# reports.py - Report generation and visualizations

from datetime import datetime
from .expense import Expense


class Reports:
    """Generates text-based reports and visualizations."""

    BAR_WIDTH = 30

    def __init__(self, manager):
        self.manager = manager

    # ── Monthly Report ────────────────────────────────────────────────────────

    def monthly_report(self, year: int = None, month: int = None):
        now = datetime.now()
        year = year or now.year
        month = month or now.month
        month_name = datetime(year, month, 1).strftime("%B %Y")

        expenses = self.manager.get_by_month(year, month)
        total = self.manager.get_total(expenses)
        cat_totals = self.manager.get_category_totals(expenses)

        print("\n" + "=" * 60)
        print(f"  MONTHLY REPORT — {month_name}")
        print("=" * 60)

        if not expenses:
            print("  No expenses recorded for this month.")
            return

        print(f"\n  Total Expenses : ₹{total:,.2f}")
        print(f"  Transactions   : {len(expenses)}")
        if expenses:
            avg = total / len(expenses)
            print(f"  Average        : ₹{avg:,.2f}")

        print(f"\n  {'CATEGORY':<16} {'AMOUNT':>10}  BAR")
        print("  " + "-" * 56)
        for cat, amt in cat_totals.items():
            pct = (amt / total * 100) if total else 0
            bar = "█" * int(pct / 100 * self.BAR_WIDTH)
            print(f"  {cat:<16} ₹{amt:>9,.2f}  {bar} {pct:.1f}%")

        print("\n  EXPENSE LIST:")
        print("  " + "-" * 56)
        for exp in sorted(expenses, key=lambda e: e.date):
            print(f"  {exp}")
        print("=" * 60)

    # ── Category Breakdown ────────────────────────────────────────────────────

    def category_breakdown(self):
        cat_totals = self.manager.get_category_totals()
        total = self.manager.get_total()

        print("\n" + "=" * 60)
        print("  CATEGORY BREAKDOWN (All Time)")
        print("=" * 60)

        if not cat_totals:
            print("  No expenses recorded yet.")
            return

        for cat, amt in cat_totals.items():
            pct = (amt / total * 100) if total else 0
            bar = "█" * int(pct / 100 * self.BAR_WIDTH)
            print(f"  {cat:<16} ₹{amt:>9,.2f}  {bar} {pct:.1f}%")

        print("  " + "-" * 40)
        print(f"  {'TOTAL':<16} ₹{total:>9,.2f}")
        print("=" * 60)

    # ── Statistics ────────────────────────────────────────────────────────────

    def statistics(self):
        stats = self.manager.get_statistics()

        print("\n" + "=" * 60)
        print("  OVERALL STATISTICS")
        print("=" * 60)

        if not stats:
            print("  No data available.")
            return

        print(f"  Total Transactions : {stats['total_expenses']}")
        print(f"  Total Spent        : ₹{stats['total_amount']:,.2f}")
        print(f"  Average Expense    : ₹{stats['average_expense']:,.2f}")
        print(f"  Highest Expense    : ₹{stats['max_expense']:,.2f}")
        print(f"  Lowest Expense     : ₹{stats['min_expense']:,.2f}")
        print(f"  Categories Used    : {stats['categories_used']}")

        # Monthly trend (last 6 months)
        print("\n  MONTHLY TREND (Last 6 Months):")
        print("  " + "-" * 40)
        now = datetime.now()
        for i in range(5, -1, -1):
            month = now.month - i
            year = now.year
            while month <= 0:
                month += 12
                year -= 1
            monthly_exp = self.manager.get_by_month(year, month)
            amt = self.manager.get_total(monthly_exp)
            label = datetime(year, month, 1).strftime("%b %Y")
            bar = "█" * int(min(amt / max(1, stats['total_amount'] / 6 * 2), 1) * 20)
            print(f"  {label:<10} ₹{amt:>8,.2f}  {bar}")
        print("=" * 60)

    # ── Budget Status ─────────────────────────────────────────────────────────

    def budget_status(self):
        status = self.manager.get_budget_status()

        print("\n" + "=" * 60)
        print("  BUDGET STATUS (Current Month)")
        print("=" * 60)

        if not status:
            print("  No budgets set. Use option 6 to set budgets.")
            return

        for cat, info in status.items():
            bar_fill = int(min(info["percent"], 100) / 100 * self.BAR_WIDTH)
            bar = "█" * bar_fill + "░" * (self.BAR_WIDTH - bar_fill)
            flag = " ⚠ OVER BUDGET!" if info["remaining"] < 0 else ""
            print(f"\n  {cat}")
            print(f"  Budget: ₹{info['budget']:,.2f}  |  Spent: ₹{info['spent']:,.2f}  |  Left: ₹{info['remaining']:,.2f}{flag}")
            print(f"  [{bar}] {info['percent']}%")
        print("=" * 60)

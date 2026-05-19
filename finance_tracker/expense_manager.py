# expense_manager.py - Manages collections of expenses

from .expense import Expense
from datetime import datetime


class ExpenseManager:
    """Handles all operations on a collection of expenses."""

    def __init__(self):
        self.expenses = []
        self.budgets = {}  # category -> budget amount

    def add_expense(self, expense: Expense):
        self.expenses.append(expense)

    def remove_expense(self, expense_id: str) -> bool:
        for i, exp in enumerate(self.expenses):
            if exp.expense_id == expense_id:
                del self.expenses[i]
                return True
        return False

    def get_all(self):
        return sorted(self.expenses, key=lambda e: e.date, reverse=True)

    def search(self, keyword="", category=None, start_date=None, end_date=None):
        results = self.expenses[:]
        if keyword:
            kw = keyword.lower()
            results = [e for e in results if kw in e.description.lower() or kw in e.category.lower()]
        if category:
            results = [e for e in results if e.category == category]
        if start_date:
            results = [e for e in results if e.date >= start_date]
        if end_date:
            results = [e for e in results if e.date <= end_date]
        return sorted(results, key=lambda e: e.date, reverse=True)

    def get_by_month(self, year: int, month: int):
        month_str = f"{year}-{month:02d}"
        return [e for e in self.expenses if e.date.startswith(month_str)]

    def get_total(self, expenses=None):
        target = expenses if expenses is not None else self.expenses
        return round(sum(e.amount for e in target), 2)

    def get_category_totals(self, expenses=None):
        target = expenses if expenses is not None else self.expenses
        totals = {}
        for e in target:
            totals[e.category] = round(totals.get(e.category, 0) + e.amount, 2)
        return dict(sorted(totals.items(), key=lambda x: x[1], reverse=True))

    def set_budget(self, category: str, amount: float):
        self.budgets[category] = round(float(amount), 2)

    def get_budget_status(self):
        current_month = datetime.now()
        monthly = self.get_by_month(current_month.year, current_month.month)
        cat_totals = self.get_category_totals(monthly)
        status = {}
        for cat, budget in self.budgets.items():
            spent = cat_totals.get(cat, 0)
            status[cat] = {
                "budget": budget,
                "spent": spent,
                "remaining": round(budget - spent, 2),
                "percent": round((spent / budget) * 100, 1) if budget > 0 else 0
            }
        return status

    def get_statistics(self):
        if not self.expenses:
            return None
        amounts = [e.amount for e in self.expenses]
        return {
            "total_expenses": len(self.expenses),
            "total_amount": self.get_total(),
            "average_expense": round(sum(amounts) / len(amounts), 2),
            "max_expense": max(amounts),
            "min_expense": min(amounts),
            "categories_used": len(set(e.category for e in self.expenses))
        }

    def to_dict_list(self):
        return [e.to_dict() for e in self.expenses]

    def load_from_dict_list(self, data: list):
        self.expenses = [Expense.from_dict(d) for d in data]

# expense.py - Expense data model

from datetime import datetime


class Expense:
    """Represents a single expense entry."""

    VALID_CATEGORIES = [
        "Food", "Transport", "Entertainment", "Shopping",
        "Health", "Education", "Bills", "Other"
    ]

    def __init__(self, amount, category, description, date=None, expense_id=None):
        self.expense_id = expense_id or self._generate_id()
        self.amount = self._validate_amount(amount)
        self.category = self._validate_category(category)
        self.description = self._validate_description(description)
        self.date = date or datetime.now().strftime("%Y-%m-%d")

    def _generate_id(self):
        import uuid
        return str(uuid.uuid4())[:8]

    def _validate_amount(self, amount):
        try:
            value = float(amount)
            if value <= 0:
                raise ValueError("Amount must be positive.")
            return round(value, 2)
        except (TypeError, ValueError):
            raise ValueError(f"Invalid amount: '{amount}'. Must be a positive number.")

    def _validate_category(self, category):
        if category not in self.VALID_CATEGORIES:
            raise ValueError(f"Invalid category '{category}'. Choose from: {', '.join(self.VALID_CATEGORIES)}")
        return category

    def _validate_description(self, description):
        desc = str(description).strip()
        if not desc:
            raise ValueError("Description cannot be empty.")
        if len(desc) > 200:
            raise ValueError("Description too long (max 200 characters).")
        return desc

    def to_dict(self):
        return {
            "expense_id": self.expense_id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            date=data.get("date"),
            expense_id=data.get("expense_id")
        )

    def __str__(self):
        return f"[{self.date}] {self.category:<14} ₹{self.amount:>8.2f}  -  {self.description}"

    def __repr__(self):
        return f"Expense(id={self.expense_id}, amount={self.amount}, category={self.category})"

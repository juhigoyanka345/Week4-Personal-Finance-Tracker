# 💰 Personal Finance Tracker — Week 4 Project

A fully modular command-line finance tracker built in Python, covering file handling, error management, CSV/JSON I/O, and clean code organisation.

---

## 📁 Project Structure

```
week4-finance-tracker/
├── finance_tracker/
│   ├── __init__.py
│   ├── main.py           ← App controller & menus
│   ├── expense.py        ← Expense data model + validation
│   ├── expense_manager.py← CRUD, search, budgets, stats
│   ├── file_handler.py   ← JSON save/load, CSV export, backups
│   ├── reports.py        ← Text-based reports & visualisations
│   └── utils.py          ← Input helpers & display utilities
├── data/
│   ├── expenses.json     ← Auto-created on first run
│   ├── backup/           ← Backup files stored here
│   └── exports/          ← CSV exports stored here
├── tests/
│   ├── test_expense.py
│   ├── test_file_handler.py
│   └── test_reports.py
├── requirements.txt
├── .gitignore
├── README.md
└── run.py                ← ▶ START HERE
```

---

## ▶️ How to Run

### Prerequisites
- Python 3.8 or higher
- No pip installs needed (standard library only)

### Launch the app
```bash
python run.py
```

### Run all tests
```bash
python -m pytest tests/
# or without pytest:
python -m unittest discover tests/
```

---

## ✨ Features

| Feature | Description |
|---|---|
| Add Expenses | Date, amount, category, description with full validation |
| View All | Sorted list with totals |
| Search & Filter | By keyword, category, and date range |
| Monthly Report | Bar-chart style breakdown by category |
| Category Breakdown | All-time spending by category |
| Budget Tracking | Set monthly budgets, see over/under status |
| CSV Export | Export all expenses to timestamped CSV |
| CSV Import | Import expenses from an existing CSV |
| Statistics | Totals, averages, monthly trend (6 months) |
| Backup / Restore | One-click backup + restore from any backup |
| Data Persistence | Auto-saves to `data/expenses.json` on every change |

---

## 📚 Concepts Covered (Week 4)

- ✅ File Operations — read/write JSON & CSV
- ✅ Error Handling — `try/except` for all file operations
- ✅ Context Managers — `with open(...)` throughout
- ✅ Code Organisation — 6 separate modules
- ✅ Data Validation — input validation in model & UI layers
- ✅ Backup & Recovery — automated backup system

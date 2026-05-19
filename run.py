# run.py - Entry point to launch the application
import sys
import os

# Ensure the project root is in the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from finance_tracker.main import FinanceTracker


def main():
    tracker = FinanceTracker()
    tracker.run()


if __name__ == "__main__":
    main()

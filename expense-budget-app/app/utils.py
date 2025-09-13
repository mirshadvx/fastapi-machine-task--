from datetime import datetime, timedelta
from enum import Enum
from fastapi import HTTPException

class Category(str, Enum):
    Food = "Food"
    Transport = "Transport"
    Entertainment = "Entertainment"
    Utilities = "Utilities"
    Other = "Other"

def validate_category(category: str) -> None:
    if category not in [cat.value for cat in Category]:
        raise HTTPException(status_code=400, detail="Invalid category")

def filter_expenses_by_date(expenses, day=None, week=None, month=None, year=None):
    filtered_expenses = expenses
    if day:
        date = datetime.strptime(day, "%Y-%m-%d").date()
        filtered_expenses = [expense for expense in expenses if expense.created_at.date() == date]
    elif week and year:
        week_start = datetime.strptime(f"{year}-W{week}-1", "%Y-W%W-%w").date()
        week_end = week_start + timedelta(days=6)
        filtered_expenses = [expense for expense in expenses if week_start <= expense.created_at.date() <= week_end]
    elif month and year:
        filtered_expenses = [expense for expense in expenses if expense.created_at.year == int(year) and expense.created_at.month == int(month)]
    
    return filtered_expenses
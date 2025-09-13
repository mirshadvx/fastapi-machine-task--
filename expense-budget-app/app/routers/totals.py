from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.user import User
from app.models.expense import Expense
from app.database import get_db

router = APIRouter()

@router.get("/totals/{user_id}")
async def get_budget_summary(user_id: int, db: AsyncSession = Depends(get_db)):
    user_result = await db.execute(select(User).where(User.user_id == user_id))
    user = user_result.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    total_salary = user.salary

    expenses_result = await db.execute(select(Expense).where(Expense.user_id == user_id))
    expenses = expenses_result.scalars().all()

    total_expense = sum(expense.amount for expense in expenses)
    remaining_amount = total_salary - total_expense

    category_breakdown = {}
    for expense in expenses:
        category_breakdown[expense.category] = category_breakdown.get(expense.category, 0) + expense.amount

    return {
        "total_expense": total_expense,
        "total_salary": total_salary,
        "remaining_amount": remaining_amount,
        "category_breakdown": category_breakdown
    }
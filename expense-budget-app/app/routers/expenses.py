from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.expense import Expense
from app.schemas.expense import ExpenseCreate, ExpenseOut, ExpenseCategory
from app.database import get_db
from app.models.user import User
from datetime import datetime, timedelta

router = APIRouter()

@router.post("/expenses/", response_model=ExpenseOut)
async def create_expense(expense: ExpenseCreate, db: AsyncSession = Depends(get_db)):
    user_result = await db.execute(select(User).where(User.user_id == expense.user_id))
    user = user_result.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if expense.amount <= 0:
        raise HTTPException(status_code=400, detail="Expense amount must be greater than 0")
    
    if expense.category not in ExpenseCategory.__members__:
        raise HTTPException(status_code=400, detail="Invalid category")

    new_expense = Expense(
        user_id=expense.user_id,
        name=expense.name,
        amount=expense.amount,
        category=expense.category.value,
        created_at=datetime.utcnow()
    )
    db.add(new_expense)
    await db.commit()
    await db.refresh(new_expense)
    return new_expense

@router.get("/expenses/{user_id}", response_model=list[ExpenseOut])
async def list_expenses(
    user_id: int,
    db: AsyncSession = Depends(get_db),
    day: str = None,
    week: int = None,
    year: int = None,
    month: int = None,
    category: str = None
):
    user_result = await db.execute(select(User).where(User.user_id == user_id))
    user = user_result.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    query = select(Expense).where(Expense.user_id == user_id)

    if day:
        try:
            date_obj = datetime.strptime(day, "%Y-%m-%d").date()
            query = query.where(Expense.created_at >= datetime.combine(date_obj, datetime.min.time()),
                                Expense.created_at <= datetime.combine(date_obj, datetime.max.time()))
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid day format")
    if week and year:
        try:
            week_start = datetime.strptime(f"{year}-W{week}-1", "%Y-W%W-%w").date()
            week_end = week_start + timedelta(days=6)
            query = query.where(Expense.created_at >= datetime.combine(week_start, datetime.min.time()),
                                Expense.created_at <= datetime.combine(week_end, datetime.max.time()))
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid week/year format")
    if month and year:
        try:
            month_start = datetime(year, month, 1)
            if month == 12:
                month_end = datetime(year + 1, 1, 1) - timedelta(seconds=1)
            else:
                month_end = datetime(year, month + 1, 1) - timedelta(seconds=1)
            query = query.where(Expense.created_at >= month_start, Expense.created_at <= month_end)
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid month/year format")
    if category:
        query = query.where(Expense.category == category)

    expenses_result = await db.execute(query)
    return expenses_result.scalars().all()
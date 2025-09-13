from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional
from datetime import datetime

class ExpenseCategory(str, Enum):
    Food = "Food"
    Transport = "Transport"
    Entertainment = "Entertainment"
    Utilities = "Utilities"
    Other = "Other"

class ExpenseCreate(BaseModel):
    user_id: int
    name: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)
    category: ExpenseCategory

class ExpenseOut(BaseModel):
    expense_id: int
    user_id: int
    name: str
    amount: float
    category: ExpenseCategory
    created_at: datetime

    class Config:
        orm_mode = True
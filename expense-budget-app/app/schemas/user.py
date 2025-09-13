from pydantic import BaseModel, Field, constr
from typing import Optional

class UserCreate(BaseModel):
    username: constr(min_length=1)  # Username must be at least 1 character
    password: constr(min_length=1)  # Password must be at least 1 character
    salary: Optional[float] = Field(0.0, ge=0)  # Salary must be >= 0.0, default is 0.0

class UserOut(BaseModel):
    user_id: int
    username: str
    salary: float

    class Config:
        orm_mode = True  # Enable ORM mode to work with SQLAlchemy models
from sqlalchemy import Column, Integer, String, Float
from app.models import Base

class User(Base):
    __tablename__ = 'users'

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, unique=True, nullable=False)
    salary = Column(Float, default=0.0)
    password = Column(String, nullable=False)
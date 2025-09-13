from fastapi import FastAPI
from app.routers import users, expenses, totals
from app.database import init_db

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    await init_db()

app.include_router(users.router)
app.include_router(expenses.router)
app.include_router(totals.router)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Expense & Budget Management Application"}
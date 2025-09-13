# Expense & Budget Management Application

## Overview
This is a FastAPI application designed for tracking expenses, managing salary, and viewing budget breakdowns. Users can create accounts, log their expenses, and get a summary of their financial status.

## Features
- User registration and management
- Expense tracking with categorization
- Budget summary with total expenses and remaining amount
- Filtering options for expenses by date and category
- Asynchronous database operations for improved performance
- JWT authentication for secure access

## Technologies Used
- FastAPI: A modern web framework for building APIs with Python 3.6+ based on standard Python type hints.
- SQLAlchemy: A SQL toolkit and Object-Relational Mapping (ORM) system for Python.
- Alembic: A lightweight database migration tool for use with SQLAlchemy.
- SQLite: A lightweight disk-based database.

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd expense-budget-app
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Set up the database:
   - Configure the database URL in `alembic.ini`.
   - Run migrations:
     ```
     alembic upgrade head
     ```

## Usage
1. Start the FastAPI application:
   ```
   uvicorn app.main:app --reload
   ```

2. Access the API documentation at `http://127.0.0.1:8000/docs`.

## API Endpoints
- **User Management**
  - `POST /users/`: Create a new user.
  
- **Expense Management**
  - `POST /expenses/`: Create a new expense.
  - `GET /expenses/{user_id}`: List expenses for a user with optional filters.

- **Budget Summary**
  - `GET /totals/{user_id}`: Get the budget summary for a user.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.
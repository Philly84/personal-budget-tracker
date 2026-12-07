# Personal Budget Tracker

A RESTful API for tracking personal income and expenses with real-time balance summaries.

## Features

- Add income and expense transactions via REST API
- Retrieve a summary of total income, expenses, and current balance
- SQLite database with automatic table creation

## Tech Stack

- Python 3
- Flask
- Flask-SQLAlchemy
- SQLite

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/personal-budget-tracker.git
cd personal-budget-tracker

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install flask flask-sqlalchemy
```
## Running the App:
python app.py


# API Endpoints
POST/ transactions
## Request body:
{
    "description": "Salary",
    "amount": 2000,
    "type": "income"
}   

## Response (201):
{
    "message": "Transaction added successfully",
    "transaction": {
        "id": 1,
        "description": "Salary",
        "amount": 2000.0,
        "type": "income",
        "date": "2026-12-07"
    }
}   

## GET Summary
Get the financial summary

## Response (200):
{
    "total_income": 2000.0,
    "total_expense": 950.0,
    "balance": 1050.0
}   

## Project Structure
personal-budget-tracker/
├── app.py
├── .gitignore
├── README.md
└── instance/
    └── budget.db   

## License
MIT


Remember to replace `yourusername` with your actual GitHub username before saving.   
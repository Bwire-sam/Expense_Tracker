# Expense Tracker Desktop App

A native desktop application for tracking, analyzing, and managing personal expenses, built with **Python**, **PySide6**, and **PostgreSQL**.

## ✨ Features
- **User Authentication:** Secure login and user management (`auth.py`).
- **Expense Tracking:** Log, categorize, and manage daily transactions.
- **Spending Analytics:** Insights and summaries of your expense habits (`analytics.py`).
- **Light & Dark Mode:** Seamless theme switching for comfortable viewing (`ui/`).
- **PostgreSQL Storage:** Reliable relational database backend (`schema.sql`, `database.py`).

## 🛠️ Tech Stack
- **Language:** Python
- **GUI Framework:** PySide6 (Qt for Python)
- **Database:** PostgreSQL (`psycopg`)

## 📂 Project Structure
```text
Expense_Tracker/
├── ui/             # UI components and Light/Dark mode themes
├── analytics.py    # Expense summaries and data analysis
├── auth.py         # User authentication logic
├── database.py     # PostgreSQL connection handling
├── main.py         # Application entry point
├── models.py       # Data models
└── schema.sql      # PostgreSQL database schema
```

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com
cd Expense_Tracker
```

### 2. Set up a virtual environment & install dependencies
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# Install required packages:
pip install PySide6 psycopg python-dotenv
```

### 3. Configure the PostgreSQL database
1. Create a new PostgreSQL database (e.g., `expense_tracker`).
2. Run `schema.sql` against your database to create the required tables.
3. Create a `.env` file in the root directory with your database credentials:
```env
DB_NAME=expense_tracker
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 4. Run the application
```bash
python main.py
```

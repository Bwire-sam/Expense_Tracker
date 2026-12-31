# Expense Tracker Desktop App

A minimalist desktop application for tracking and managing personal expenses, built with **Python**, **PySide6**, and **PostgreSQL**.

## ✨ Current Features (v1)
- **Minimalist UI:** Clean, distraction-free interface with seamless **Light and Dark mode** switching (`ui/`).
- **User Authentication:** Secure login and user management (`auth.py`).
- **Expense Tracking:** Log and organize daily transactions (`models.py`).
- **Spending Summaries:** Basic expense summaries (`analytics.py`).
- **PostgreSQL Storage:** Reliable relational database backend (`schema.sql`, `database.py`).

## 🗺️ Roadmap (In Progress)
- [ ] **Charts & Graphs:** Visual spending breakdowns using NumPy, Pandas, and Matplotlib.
- [ ] **Edit Transactions:** Modify existing expense entries directly from the UI.
- [ ] **Search & Date Filters:** Filter expenses by keyword, category, or custom date range.
- [ ] **Data Export:** Export transaction history to Excel (`.xlsx`) and PDF reports.

## 🛠️ Tech Stack
- **Language:** Python
- **GUI Framework:** PySide6 (Qt for Python)
- **Database:** PostgreSQL (`psycopg`)

## 📂 Project Structure
```text
Expense_Tracker/
├── ui/             # Minimalist UI components and Light/Dark mode themes
├── analytics.py    # Expense summaries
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

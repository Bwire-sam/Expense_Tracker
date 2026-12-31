from decimal import Decimal
from datetime import date
from database import get_connection

#Category Operations

def get_categories(user_id: int, cat_type: str | None = None) -> list[dict]:
    """Fetch categories for a specific user, optionally filtered by 'income' or 'expense'."""
    conn = get_connection()
    try:

        with conn.cursor() as cur:
            if cat_type:
                cur.execute(
                    """
                    SELECT category_id,name,type
                    FROM categories 
                    WHERE user_id = %s
                    ORDER BY name ASC;
                """,
                (user_id,),

                )
            else:
                cur.execute(
                    """
                    SELECT category_id, name, type
                    FROM categories
                    WHERE user_id = %s AND type = %s
                    ORDER BY name ASC;
                    """,
                    (user_id, cat_type),
                )
                return cur.fetchall()
    finally:
        conn.close()

def add_category(user_id: int, name: str, cat_type: str)  -> tuple[bool, str]:
    """Add a custom category for active users (Prevents case insensitive duplicates)."""
    name = name.strip()

    if not name:
        return False, "Category name cannot be empty."
    if cat_type not in("income","expense"):
        return False, "Category type must be 'income' or 'expense'."
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT 1 FROM categories
                WHERE user_id = %s AND LOWER(name) = LOWER(%s) AND type = %s;
                """,
                (user_id, name, cat_type),
            )
            if cur.fetchone():
                return False, f"'{name}' already exists under {cat_type}."

            cur.execute(
                """
                INSERT INTO categories (user_id, name, type)
                VALUES(%s, %s, %s);

                """,
                (user_id, name, cat_type),
            )
        return True, "Category added successfully."
    except Exception as e:
        return False, f"Database error: {e}"
    finally:
        conn.close()

def delete_category(user_id: int, category_id: int) -> bool:
    """Delete a categorhy (existing transactions keep category_id = NULL)."""
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:

                cur.execute(
                    "DELETE FROM categories WHERE category_id = %s AND user_id = %s;",
                    (category_id, user_id),
                )
                return cur.rowcount > 0
    finally:
        conn.close()

#TRANSACTION OPERATIONS(CRUD)

def add_transactions(
        user_id: int,
        category_id: int | None,
        amount: Decimal,
        transaction_date: date,
        payment_method: str,
        note: str = "",
) -> tuple[bool, str]:
    """Insert a new income or expense transaction"""
    if amount <= Decimal("0.00"):
        return False, "Amount must be greater than 0.00."

    conn = get_connection()

    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO transactions
                        (user_id, category_id, amount, transaction_date, payment_method, note)
                    VALUES (%s, %s, %s, %s, %s, %s);

                    """,
                    (user_id, category_id, amount, transaction_date, payment_method.strip(), note.strip()),
                )
        return True, "Transaction logged."
    except Exception as e:
        return False, f"Failde to add transaction: {e}"
    finally:
        conn.close()

def get_transactions(
        user_id: int,
        start_date: date | None = None,
        end_date: date | None = None,
        category_id: int | None = None,
) -> list[dict]:
    """Retrieve user transactions joined with category details."""
    query = """
        SELECT
            t.transaction_id,
            t.transaction_date,
            COALESCE(c.type, 'expense') AS type,
            COALESCE(c.name, 'Uncategorized') AS category_name,
            t.category_id,
            t.payment_method,
            t.amount,
            COALESCE(t.note, '') AS note
        FROM transactions t
        LEFT JOIN categories c ON t.category_id = c.category_id
        WHERE t.user_id = %s
    """
    params: list = [user_id]

    if start_date:
        query += "And t.transaction_date >= %s"
        params.append(start_date)

    if end_date:
        query += "And t.transaction_date <= %s"
        params.append(end_date)

    if category_id:
        query += "And t.category_id = %s"
        params.append(category_id)

    query += "ORDER BY t.transaction_date DESC, t.transaction_id DESC;"

    conn= get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(query, tuple(params))
            return cur.fetchall()
    finally:
        conn.close()

def update_transaction(
       user_id: int,
       transaction_id: int,
       category_id: int,
       amount: Decimal,
       transaction_date: date,
       payment_method: str,
       note:str,
) -> tuple[bool, str]:
    """Update an existing list belonging to the active user."""
    if amount <= Decimal("0.00"):
        return False, "Amount must be greater than 0.00."

    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    UPDATE transactions
                    SET category_id = %s,
                        amount = %s,
                        transaction_date = %s,
                        payment_method = %s,
                        note = %s

                    WHERE transaction_id = %s AND user_id = %s
                    """,
                    (
                        category_id,
                        amount,
                        transaction_date,
                        payment_method.strip(),
                        note.strip(),
                        transaction_id,
                        user_id,
                    ),
                )
                if cur.rowcount == 0:
                    return False, "Transaction not found."
        return True, "Transaction updated."
    except Exception as e:
        return False, f"Update failed: {e}"
    finally:
        conn.close()

def delete_trannsaction(user_id: int, transaction_id: int) -> bool:
    """Delete a transaction by ID for the active user."""
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM transactions WHERE transaction_id = %s;",
                    (transaction_id, user_id),
                )
                return cur.rowcount > 0
    finally:
        conn.close()


#KPI SUMMARY QUERIES

def get_kpi_totals(user_id: int) -> dict[str, Decimal]:
    """Calculate Total Income, Total Expenses, and Net Balance for the user."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    COALESCE(SUM(CASE WHEN c.type = 'income' THEN t.amount ELSE 0 END), 0.00) AS total_income,
                    COALESCE(SUM(CASE WHEN COALESCE(c.type, 'expense') = 'expense' THEN t.amount ELSE 0 END), 0.00) AS total_expense
                FROM transactions t
                LEFT JOIN categories c ON t.category_id = c.category_id
                WHERE T.USER_ID = %s;
                """,
                (user_id,),
            )
            row = cur.fetchone()
            income = Decimal(str(row["total_income"]))
            expense = Decimal(str(row["total_expense"]))
            return{
                "income": income,
                "expense": expense,
                "balance": income - expense,
            }
    finally:
        conn.close()

# MILESTONE 3 VERIFICATION TEST

if __name__ == "__main__":
    from auth import DEFAULT_CATEGORIES

    # 1. Fetch actual user_id for 'testuser' (or fall back to 1)
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT user_id FROM users ORDER BY user_id ASC LIMIT 1;")
        row = cur.fetchone()
        TEST_USER_ID = row["user_id"] if row else 1
    conn.close()

    print(f"1. Fetching seeded categories for user {TEST_USER_ID}...")
    cats = get_categories(TEST_USER_ID)

    # Seed categories if this user doesn't have any yet
    if not cats:
        print("  -> No categories found; seeding defaults now...")
        for name, cat_type in DEFAULT_CATEGORIES:
            add_category(TEST_USER_ID, name, cat_type)
        cats = get_categories(TEST_USER_ID)

    print(f"  -> Found {len(cats)} categories.")

    print("2. Testing duplicate category rejection (AC-2.2)...")
    print("  ->", add_category(TEST_USER_ID, "food", "expense"))

    print("3. Adding sample Income & Expense transactions (AC-3.1)...")
    salary_id = next((c["category_id"] for c in cats if c["name"] == "Salary"), None)
    food_id = next((c["category_id"] for c in cats if c["name"] == "Food"), None)

    print("  -> Income:", add_transactions(TEST_USER_ID, salary_id, Decimal("50000.00"), date.today(), "Bank Transfer", "Monthly Salary"))
    print("  -> Expense:", add_transactions(TEST_USER_ID, food_id, Decimal("1250.50"), date.today(), "M-Pesa", "'; DROP TABLE transactions; --"))

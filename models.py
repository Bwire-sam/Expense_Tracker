from decimal import Decimal
from datetime import date
from database import get_connection

#Category Operations

def get_categories(user_id: int, cat_type: str | None = None) -> list[dict]:
    """Fetch categories for a specific user, optionally filtered by 'income' or 'expense'."""
    conn = get_connection()
    try:

        if cat_type:
            with conn.cusor() as cur:
                cur.execute(
                    """
                    SELECT category_id,name,type
                    FROM categories 
                    WHERE user_id = %s AND type = %s
                    ORDER BY name ASC;
                """,
                (user_id, cat_type),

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
        return False, "Category typr must be 'income' or 'expense'."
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
)
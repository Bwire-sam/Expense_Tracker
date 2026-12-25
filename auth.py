import bcrypt
import psycopg2
from database import get_connection

DEFAULT_CATEGORIES= [
    ("Food", "expense"),
    ("Transport","expense"),
    ("Rent/Housing","expense"),
    ("Utilities","expense"),
    ("Airtime/Data","expense"),
    ("Health", "expense"),
    ("Entertainment","expense"),
    ("Salary", "income"),
    ("Business", "income"),
    ("Other","income"),
]

def register_user(username: str, password:str) -> tuple [bool,str]:
    """Validates inputs, hash password with bcrypt, and seed default category automatically"""
    username = username.strip()

    if len (username) <3:
        return False, "Username must be atleast 3 characters."

    if len (password) < 8:
        return False, "Password must at least be 8 characters."

    pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    

    conn= get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO users(username,password_hash)
                    VALUES (%s, %s)
                    RETURNING user_id;
                    """,
                    (username, pw_hash),
                )
                user_id = cur.fetchone()["user_id"]

                cur.executemany(
                    """
                    INSERT INTO categories(user_id, name, type)
                    VALUES (%s, %s, %s);


                    """,
                    [(user_id, name, cat_type) for name, cat_type in DEFAULT_CATEGORIES]
                )
        return True, "Account created! You can now log in"
    except psycopg2.errors.UniqueViolation:
        return False, "Username already exists. Please choose a different name"

    except Exception as e:
        return False, f"Database error: {e}"

    finally:
        conn.close()

def login_user(username: str, password: str) -> dict | None:
    """Verify credentials and return {'user_id': user_id, 'username': username} if valid"""

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT user_id, username, password_hash FROM users WHERE username = %s;",
                (username.strip(),),
            )
            user = cur.fetchone()
            if user and bcrypt.checkpw(
                password.encode("utf-8"), user["password_hash"].encode("utf-8")
            ):
                return {"user_id": user["user_id"], "username": user["username"]}
            return None
    finally:
        conn.close()


if __name__ == "__main__":

    print("1. Testing valid registration")
    print("    ->", register_user("testuser", "Secret123!"))

    print("2. Testing duplicate username rejection (AC-1.2)...")
    print("    ->", register_user("testuser","Secret123!"))

    print("3. Testing short password rejection (AC-1.2)...")
    print("    ->", register_user("newuser","Secret123!"))

    print("4. Testing valid login (AC-1.3)...")
    print("    ->",login_user("testuser","Secret123!"))

    print("5. Testing invalid login rejection (AC-1.4)...")
    print("    ->", login_user("testuser", "Wrongpass!"))
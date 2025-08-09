import sqlite3
import bcrypt

USER_DB_FILE = '/var/data/admin_users.db'  # Your DB path

def verify_admin_credentials(email, input_password):
    conn = sqlite3.connect(USER_DB_FILE)
    cur = conn.cursor()

    cur.execute("SELECT password_hash FROM admin_users WHERE email = ?", (email,))
    row = cur.fetchone()
    conn.close()

    if row is None:
        print("No user found with that email.")
        return False

    stored_hash = row[0]
    # Password is stored as bytes in bcrypt; ensure proper format
    if isinstance(stored_hash, str):
        stored_hash = stored_hash.encode('utf-8')

    # Check input password against stored hashed password
    if bcrypt.checkpw(input_password.encode('utf-8'), stored_hash):
        print("Login successful!")
        return True
    else:
        print("Invalid credentials.")
        return False

# Example usage
if __name__ == "__main__":
    email = input("Email: ").strip()
    password = input("Password: ")  # For better security, use getpass.getpass()
    verify_admin_credentials(email, password)

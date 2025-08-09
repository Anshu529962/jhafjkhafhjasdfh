import os

# Your config (as you have)
USER_DB_FILE = '/var/data/admin_users.db'

# Ensure the /var/data directory exists (prevents sqlite3 errors)
os.makedirs(os.path.dirname(USER_DB_FILE), exist_ok=True)

print("User DB file path:", USER_DB_FILE)

# Check if the database file exists
if os.path.exists(USER_DB_FILE):
    print(f"Exists ✅ ({os.path.getsize(USER_DB_FILE)} bytes)")
else:
    print("Not found ❌")

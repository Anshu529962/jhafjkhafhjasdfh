import os

def get_persistent_dir():
    """
    Decide persistent directory based on environment.
    On Render -> /var/data
    Locally -> ./data folder inside project.
    """
    if os.environ.get("RENDER"):
        return "/var/data"
    else:
        return os.path.join(os.getcwd(), "data")

def main():
    # Determine and create persistent directory
    persistent_dir = get_persistent_dir()
    os.makedirs(persistent_dir, exist_ok=True)

    # Define database paths
    USER_DB_FILE = os.path.join(persistent_dir, "admin_users.db")
    DB_FILE = os.path.join(persistent_dir, "1st_year.db")
    GENERAL_MCQ_DB_FILE = os.path.join(persistent_dir, "general_mcq.db")
    TEST_DB_FILE = os.path.join(persistent_dir, "test_database.db")

    # Print the directory and DB file paths
    print("\n📂 Persistent Directory Path (current environment):")
    print(persistent_dir)

    print("\n📄 Database File Paths:")
    print(f"USER_DB_FILE          -> {USER_DB_FILE}")
    print(f"DB_FILE               -> {DB_FILE}")
    print(f"GENERAL_MCQ_DB_FILE   -> {GENERAL_MCQ_DB_FILE}")
    print(f"TEST_DB_FILE          -> {TEST_DB_FILE}")

    # Show whether the DB files exist
    print("\n✅ File Existence Check:")
    for label, path in [
        ("USER_DB_FILE", USER_DB_FILE),
        ("DB_FILE", DB_FILE),
        ("GENERAL_MCQ_DB_FILE", GENERAL_MCQ_DB_FILE),
        ("TEST_DB_FILE", TEST_DB_FILE)
    ]:
        if os.path.exists(path):
            print(f"{label}: Exists ✅ ({os.path.getsize(path)} bytes)")
        else:
            print(f"{label}: Not found ❌")

if __name__ == "__main__":
    main()

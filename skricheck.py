import os

# ===== CONFIG =====
SEARCH_DIR = "/Users/priyanshu/Desktop"  # <-- Change this to your project root
PATTERN = "var/data/"  # Path fragment to search for
FILE_EXTENSIONS = (".py", ".html", ".jinja", ".jinja2", ".txt")  # File types to check
# ==================

def scan_for_paths():
    total_checked_files = 0
    matches_absolute = []
    matches_relative = []

    print(f"\n🔍 DEBUG: Scanning directory: {SEARCH_DIR}")
    print(f"🔍 DEBUG: Looking for pattern: '{PATTERN}' in files {FILE_EXTENSIONS}")
    print("\n--- SCAN RESULTS ---\n")

    for root, dirs, files in os.walk(SEARCH_DIR):
        for file in files:
            if file.endswith(FILE_EXTENSIONS):
                total_checked_files += 1
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        for lineno, line in enumerate(f, start=1):
                            if PATTERN in line and not line.strip().startswith("#"):
                                idx = line.find(PATTERN)
                                # If pattern is at start of string (or after something other than '/'), it's relative
                                if idx == 0 or (idx > 0 and line[idx-1] != '/'):
                                    matches_relative.append((file_path, lineno, line.strip()))
                                    print(f"❌ RELATIVE: {file_path}:{lineno}: {line.strip()}")
                                else:
                                    matches_absolute.append((file_path, lineno, line.strip()))
                                    print(f"✅ ABSOLUTE: {file_path}:{lineno}: {line.strip()}")
                except Exception as e:
                    print(f"⚠️ DEBUG: Could not read {file_path}: {e}")

    print("\n--- SUMMARY ---\n")
    print(f"Total files scanned: {total_checked_files}")
    print(f"✅ Absolute path matches: {len(matches_absolute)}")
    print(f"❌ Relative path matches: {len(matches_relative)}")

    if matches_relative:
        print("\nRelative path issues found at:")
        for path, lineno, code in matches_relative:
            print(f"{path}:{lineno} → {code}")

if __name__ == "__main__":
    scan_for_paths()

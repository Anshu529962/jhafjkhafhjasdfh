import os

def find_file(start_dir, filename_to_search):
    found_paths = []
    for root, dirs, files in os.walk(start_dir):
        for file in files:
            if file == filename_to_search:
                full_path = os.path.join(root, file)
                found_paths.append(full_path)
    return found_paths

if __name__ == "__main__":
    # Change these as needed:
    search_root = "/"  # root of your server or use os.getcwd() for current folder
    filename_to_search = "2nd_year.db"  # The DB file you want to find

    print(f"Searching for '{filename_to_search}' in '{search_root}' ...")

    result = find_file(search_root, filename_to_search)

    if result:
        print("File found at:")
        for path in result:
            print(path)
    else:
        print("File not found anywhere in this directory tree.")

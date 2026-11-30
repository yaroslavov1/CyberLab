
import hashlib
import json
import os

DATABASE = "file_hashes.json"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def scan_directory(directory):
    hashes = {}

    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d != ".git"]

        for filename in files:
            path = os.path.join(root, filename)

            if os.path.abspath(path) == os.path.abspath(DATABASE):
                continue

            try:
                hashes[path] = calculate_hash(path)
            except (OSError, PermissionError) as error:
                print(f"[ERROR] {path}: {error}")

    return hashes


def save_hashes(hashes):
    with open(DATABASE, "w", encoding="utf-8") as file:
        json.dump(hashes, file, indent=4)


def load_hashes():
    if not os.path.exists(DATABASE):
        return {}

    with open(DATABASE, "r", encoding="utf-8") as file:
        return json.load(file)


def compare_hashes(old, new):
    for path in sorted(new):
        if path not in old:
            print(f"[NEW FILE] {path}")
        elif old[path] != new[path]:
            print(f"[MODIFIED] {path}")

    for path in sorted(old):
        if path not in new:
            print(f"[DELETED] {path}")


print("=== CYBERLAB FILE INTEGRITY MONITOR ===")

directory = input("Enter directory to monitor: ").strip()

if not os.path.isdir(directory):
    print("[ERROR] Directory not found!")
else:
    old_hashes = load_hashes()
    new_hashes = scan_directory(directory)

    if not old_hashes:
        print("\n[INFO] Creating initial baseline...")
    else:
        print("\n[INFO] Comparing file integrity...")

    compare_hashes(old_hashes, new_hashes)
    save_hashes(new_hashes)

    print("\n[INFO] Scan completed!")


import hashlib
import json
import os
from pathlib import Path

BASELINE_FILE = "secure/baseline.json"


# Calculate SHA-256 hash
def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)

    return sha256.hexdigest()


# Initialize files and store hashes
def initialize(directory):

    directory = Path(directory)

    if not directory.exists():
        print("Error: Path does not exist!")
        return

    if directory.is_file():
        files = [directory]
    elif directory.is_dir():
        files = [f for f in directory.rglob("*") if f.is_file()]
    else:
        print("Invalid path!")
        return

    baseline = {}

    for file_path in files:

        file_hash = calculate_hash(file_path)

        baseline[str(file_path)] = file_hash

        print(f"Hash stored: {file_path}")

    os.makedirs("secure", exist_ok=True)

    with open(BASELINE_FILE, "w") as file:
        json.dump(baseline, file, indent=4)

    os.chmod("secure", 0o700)
    os.chmod(BASELINE_FILE, 0o600)

    print("\nHashes stored successfully!")


# Check file integrity
def check_integrity(directory):

    directory = Path(directory)

    if not os.path.exists(BASELINE_FILE):
        print("Error: Baseline not found. Run init first.")
        return

    with open(BASELINE_FILE, "r") as file:
        baseline = json.load(file)

    if not directory.exists():
        print("Error: Path does not exist!")
        return

    if directory.is_file():
        files = [directory]
    elif directory.is_dir():
        files = [f for f in directory.rglob("*") if f.is_file()]
    else:
        print("Invalid path!")
        return

    current_files = {str(f) for f in files}

    if directory.is_file():
        selected_baseline = {
            path: value for path, value in baseline.items()
            if path == str(directory)
        }
    else:
        prefix = str(directory) + os.sep
        selected_baseline = {
            path: value for path, value in baseline.items()
            if path.startswith(prefix)
        }

    if not selected_baseline:
        print("No baseline found for this path!")
        return

    # Check existing files
    for file_path in selected_baseline:

        if file_path not in current_files:
            print(f"Status: DELETED - {file_path}")
            continue

        new_hash = calculate_hash(file_path)
        old_hash = selected_baseline[file_path]

        if new_hash == old_hash:
            print(f"Status: UNMODIFIED - {file_path}")
        else:
            print(f"Status: MODIFIED - {file_path}")

    # Detect new files
    for file_path in current_files:
        if file_path not in baseline:
            print(f"Status: NEW FILE - {file_path}")
def update_baseline(directory):
    directory = Path(directory)

    if not directory.exists():
        print("Error: Path does not exist!")
        return

    if not os.path.exists(BASELINE_FILE):
        print("Error: Baseline not found. Run init first.")
        return

    with open(BASELINE_FILE, "r") as file:
        baseline = json.load(file)

    if directory.is_file():
        files = [directory]
    elif directory.is_dir():
        files = [f for f in directory.rglob("*") if f.is_file()]
    else:
        print("Invalid path!")
        return

    for file_path in files:
        file_hash = calculate_hash(file_path)
        baseline[str(file_path)] = file_hash
        print(f"Baseline updated: {file_path}")

    with open(BASELINE_FILE, "w") as file:
        json.dump(baseline, file, indent=4)

    os.chmod(BASELINE_FILE, 0o600)
    print("\nBaseline update completed!")
# Main program
if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser(
        description="File Integrity Checker"
    )

    parser.add_argument("command", choices=["init", "check", "update"])
    parser.add_argument("path")

    args = parser.parse_args()

    if args.command == "init":
        initialize(args.path)

    elif args.command == "check":
        check_integrity(args.path)
    elif args.command == "update":
        update_baseline(args.path)

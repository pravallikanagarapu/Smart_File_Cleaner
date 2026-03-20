import os
import hashlib
from collections import defaultdict

# ------------------ FILE HASH FUNCTION ------------------
def calculate_hash(file_path, block_size=65536):
    hasher = hashlib.sha256()
    try:
        with open(file_path, 'rb') as f:
            for block in iter(lambda: f.read(block_size), b''):
                hasher.update(block)
        return hasher.hexdigest()
    except Exception:
        return None


# ------------------ SCAN DIRECTORY ------------------
def find_duplicates(directory):
    file_hashes = defaultdict(list)

    print("\n🔍 Scanning directory...")
    for root, _, files in os.walk(directory):
        for file in files:
            full_path = os.path.join(root, file)
            file_hash = calculate_hash(full_path)
            if file_hash:
                file_hashes[file_hash].append(full_path)

    return file_hashes


# ------------------ DISPLAY DUPLICATES ------------------
def display_duplicates(file_hashes):
    duplicates_found = False

    for file_hash, files in file_hashes.items():
        if len(files) > 1:
            duplicates_found = True
            print("\n📂 Duplicate Group:")
            for file in files:
                size = os.path.getsize(file)
                print(f"   {file}  ({size} bytes)")

    if not duplicates_found:
        print("\n✅ No duplicate files found.")

    return duplicates_found


# ------------------ SAVE REPORT ------------------
def save_report(file_hashes, report_name="duplicate_report.txt"):
    with open(report_name, "w", encoding="utf-8") as report:
        report.write("SMART FILE CLEANER - DUPLICATE REPORT\n\n")

        for file_hash, files in file_hashes.items():
            if len(files) > 1:
                report.write("Duplicate Group:\n")
                for file in files:
                    report.write(f"{file}\n")
                report.write("\n")

    print(f"\n📄 Report saved as: {report_name}")


# ------------------ MAIN FUNCTION ------------------
def main():
    print("===================================")
    print("     SMART FILE CLEANER (Python)    ")
    print("===================================")

    directory = input("\nEnter directory path to scan: ").strip()

    if not os.path.exists(directory):
        print("❌ Invalid directory path.")
        return

    file_hashes = find_duplicates(directory)
    found = display_duplicates(file_hashes)

    if found:
        choice = input("\nDo you want to save a report? (y/n): ").lower()
        if choice == 'y':
            save_report(file_hashes)

    print("\n🔒 Safe Mode Enabled (No files deleted)")
    print("✔ Scan completed successfully")


if __name__ == "__main__":
    main()

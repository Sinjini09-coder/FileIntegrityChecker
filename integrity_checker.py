import hashlib
import json
import os
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

HASH_FILE = "hashes.json"


def calculate_sha256(file_path):
    """
    Calculate SHA-256 hash of a file.
    """
    try:
        sha256 = hashlib.sha256()

        with open(file_path, "rb") as file:
            while chunk := file.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        print(Fore.RED + "File not found!")
        return None


def load_hashes():
    """
    Load saved hashes from JSON file.
    """
    if os.path.exists(HASH_FILE):
        with open(HASH_FILE, "r") as file:
            return json.load(file)

    return {}


def save_hashes(hashes):
    """
    Save hashes to JSON file.
    """
    with open(HASH_FILE, "w") as file:
        json.dump(hashes, file, indent=4)


def register_file():
    """
    Register a file and save its hash.
    """
    file_path = input("Enter file path: ")

    file_hash = calculate_sha256(file_path)

    if file_hash is None:
        return

    hashes = load_hashes()
    hashes[file_path] = file_hash
    save_hashes(hashes)

    print(Fore.GREEN + "\n✓ File registered successfully!")
    print("SHA-256:", file_hash)


def verify_file():
    """
    Verify file integrity.
    """
    file_path = input("Enter file path: ")

    hashes = load_hashes()

    if file_path not in hashes:
        print(Fore.RED + "No stored hash found for this file.")
        return

    current_hash = calculate_sha256(file_path)

    if current_hash is None:
        return

    stored_hash = hashes[file_path]

    print("\nStored Hash :", stored_hash)
    print("Current Hash:", current_hash)

    if current_hash == stored_hash:
        print(Fore.GREEN + "\n✓ FILE INTEGRITY VERIFIED")
        print(Fore.GREEN + "File has NOT been modified.")
    else:
        print(Fore.RED + "\n✗ WARNING!")
        print(Fore.RED + "File has been modified or corrupted.")


def main():
    while True:
        print(Fore.CYAN + "\n=== FILE INTEGRITY CHECKER ===")
        print("1. Register File")
        print("2. Verify File")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            register_file()

        elif choice == "2":
            verify_file()

        elif choice == "3":
            print(Fore.YELLOW + "Exiting...")
            break

        else:
            print(Fore.RED + "Invalid option. Try again.")


if __name__ == "__main__":
    main()
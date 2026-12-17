
import hashlib
import getpass

passwords = []

print("=== PASSWORD HASH GENERATOR ===")

while True:
    password = getpass.getpass("Enter password: ")

    if not password:
        print("Password cannot be empty.")
        continue

    passwords.append(password)

    choice = input("Add another password? (y/n): ")

    if choice.lower() != "y":
        break

with open("hashes.txt", "w") as file:
    for password in passwords:
        hashed = hashlib.sha256(
            password.encode("utf-8")
        ).hexdigest()

        file.write(hashed + "\n")

print("\n[+] Password hashes generated successfully.")
print("[+] Saved to hashes.txt")

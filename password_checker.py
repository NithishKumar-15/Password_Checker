
import re
import getpass
from zxcvbn import zxcvbn


def check_password(password):
    criteria = {
        "Minimum 15 characters": len(password) >= 15,
        "Uppercase letter": bool(re.search(r"[A-Z]", password)),
        "Lowercase letter": bool(re.search(r"[a-z]", password)),
        "Numeric digit": bool(re.search(r"[0-9]", password)),
        "Special character": bool(re.search(r"[^a-zA-Z0-9\s]", password))
    }

    print("\n--- Password Complexity Analysis ---")

    for criterion, passed in criteria.items():
        status = "PASS" if passed else "FAIL"
        print(f"{criterion}: {status}")

    result = zxcvbn(password)

    score = result["score"]

    strength = {
        0: "Very Weak",
        1: "Weak",
        2: "Moderate",
        3: "Strong",
        4: "Very Strong"
    }

    print("\n--- Password Strength Analysis ---")
    print(f"Score: {score}/4")
    print(f"Strength: {strength[score]}")
    print(f"Estimated guesses: {result['guesses']}")

    print("\n--- Estimated Cracking Time ---")

    for attack, duration in result["crack_times_display"].items():
        print(f"{attack.replace('_', ' ').title()}: {duration}")

    print("\n--- Security Recommendations ---")

    feedback = result["feedback"]

    if feedback["warning"]:
        print(feedback["warning"])

    for suggestion in feedback["suggestions"]:
        print(f"- {suggestion}")

    if len(password) < 15:
        print("- Consider using at least 15 characters.")

    if score >= 3:
        print("- Avoid reusing this password on other accounts.")

    print("- Enable multi-factor authentication.")


def main():
    print("=" * 45)
    print("     PASSWORD STRENGTH ASSESSMENT TOOL")
    print("=" * 45)

    while True:
        password = getpass.getpass("\nEnter a test password: ")

        if not password or len(password) > 72:
            print("Enter a password between 1 and 72 characters.")
            continue

        check_password(password)

        choice = input("\nCheck another password? (y/n): ")

        if choice.lower() != "y":
            print("Exiting password assessment tool.")
            break


if __name__ == "__main__":
    main()

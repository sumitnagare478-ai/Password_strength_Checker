"""Password Strength Checker: rates a password and says how to improve it.

The password is read with getpass and is never printed, logged or saved.
"""

import getpass
import sys
import warnings

MIN_LENGTH = 12        # length needed to pass the length check
VERY_SHORT = 8         # anything shorter is always Weak
RUN_LIMIT = 3          # this many identical characters in a row is a "long run"

COMMON_PASSWORDS = {
    "password", "password1", "password123", "passw0rd", "123456", "12345678",
    "123456789", "1234567890", "qwerty", "qwerty123", "abc123", "111111",
    "123123", "admin", "welcome", "letmein", "iloveyou", "monkey", "dragon",
    "football",
}


def is_common(password):
    """True if it is a common password, even with digits or symbols added."""
    lowered = password.lower()
    symbols = "!@#$%^&*()-_=+.?"
    candidates = (
        lowered,
        lowered.rstrip(symbols),                 # "123456!" -> "123456"
        lowered.rstrip(symbols + "0123456789"),  # "Password2024!" -> "password"
    )
    return any(c in COMMON_PASSWORDS for c in candidates)


def has_long_run(password):
    """True if any character appears RUN_LIMIT or more times in a row."""
    count = 1
    for previous, current in zip(password, password[1:]):
        count = count + 1 if current == previous else 1
        if count >= RUN_LIMIT:
            return True
    return False


def check_password(password):
    """Return (label, score, advice). The password is not included in any of them."""
    common = is_common(password)
    checks = [
        (len(password) >= MIN_LENGTH,
         f"Make it at least {MIN_LENGTH} characters long."),
        (any(c.islower() for c in password),
         "Add a lowercase letter (a-z)."),
        (any(c.isupper() for c in password),
         "Add an uppercase letter (A-Z)."),
        (any(c.isdigit() for c in password),
         "Add a digit (0-9)."),
        (any(not c.isalnum() for c in password),
         "Add a special character (such as ! @ # ?)."),
        (not common,
         "Do not use a common password, even with numbers or symbols added."),
        (not has_long_run(password),
         f"Do not repeat a character {RUN_LIMIT} or more times in a row."),
    ]

    score = sum(passed for passed, _ in checks)
    advice = [message for passed, message in checks if not passed]

    if common or len(password) < VERY_SHORT or score <= 3:
        label = "Weak"
    elif len(password) >= MIN_LENGTH and score >= 6 and not has_long_run(password):
        label = "Strong"
    else:
        label = "Medium"

    return label, score, advice


def main():
    # If the terminal cannot hide typing, stop instead of showing the password.
    warnings.simplefilter("error", getpass.GetPassWarning)
    try:
        password = getpass.getpass("Enter a password to check: ")
    except getpass.GetPassWarning:
        sys.exit("Cannot hide input here. Run this in a normal terminal or Colab.")
    except (EOFError, KeyboardInterrupt):
        sys.exit("\nCancelled.")

    label, score, advice = check_password(password)

    print(f"\nStrength: {label} (score {score}/7)")
    if advice:
        print("To make it stronger:")
        for message in advice:
            print(f" - {message}")
    else:
        print("All checks passed.")


if __name__ == "__main__":
    main()

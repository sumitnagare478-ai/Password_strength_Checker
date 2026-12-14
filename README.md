# Password Strength Checker

A Python program that rates a password as **Weak**, **Medium** or **Strong** and says how to make it stronger.

## How to run

Needs Python 3. No extra packages.

```bash
python3 password_checker.py
```

(On Windows, use `python password_checker.py`.)

The password is hidden while you type. In Google Colab, upload the file and run `%run password_checker.py`.

## How the score works

Each rule passed gives 1 point, for a maximum of 7. Every rule missed adds one line of advice.

| # | Rule |
|---|------|
| 1 | At least 12 characters |
| 2 | Has a lowercase letter |
| 3 | Has an uppercase letter |
| 4 | Has a digit |
| 5 | Has a special character (anything that is not a letter or digit, including a space) |
| 6 | Is not a common password (also catches forms such as `Password2024!`) |
| 7 | No character repeated 3 or more times in a row |

The label is decided in this order:

1. **Weak**: a common password, shorter than 8 characters, or a score of 3 or less.
2. **Strong**: at least 12 characters, a score of 6 or more, and no long run.
3. **Medium**: everything else.

## Privacy

The password is read with `getpass`. It is never printed, logged or written to a file. If the terminal cannot hide input, the program stops.

## Test results

These are made-up test passwords. Do not use any of them for a real account.

| Password | Score | Rating | What it misses |
|----------|-------|--------|----------------|
| `password123` | 3/7 | Weak | length, uppercase, special character, common |
| `qwerty` | 2/7 | Weak | length, uppercase, digit, special character, common |
| `sunshine` | 3/7 | Weak | length, uppercase, digit, special character |
| `Sunshine42` | 5/7 | Medium | length, special character |
| `aaaBBB111!!!` | 6/7 | Medium | repeated characters |
| `correct-horse-battery` | 5/7 | Medium | uppercase, digit |
| `T7#mq!Vz9&Lp2wK` | 7/7 | Strong | nothing |

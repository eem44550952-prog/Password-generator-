import secrets
import string
import time

DEFAULT_LENGTH = 16


def generate_secure_password(length):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    characters = lowercase + uppercase + digits + symbols

    for _ in range(length - 4):
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def get_password_length():
    while True:
        user_input = input(
            f"\nPassword length (Press Enter for {DEFAULT_LENGTH}) -> "
        ).strip()

        if user_input == "":
            return DEFAULT_LENGTH

        try:
            length = int(user_input)

            if length < 4:
                print("Password must be at least 4 characters long.")
                continue

            return length

        except ValueError:
            print("Please enter a valid number.")


def ask_yes_no(prompt):
    while True:
        choice = input(prompt).strip().lower()

        if choice in ("y", "n"):
            return choice

        print("Please enter y or n.")


def main():
    print(r"""
  _____                                 _____                                  _
 / ____|                               |  __ \                                | |
| (___   ___  ___ _   _ _ __ ___ ______| |__) |_ _ ___ _____      _____  _ __| |
 \___ \ / _ \/ __| | | | '__/ _ \______|  ___/ _` / __/ __\ \ /\ / / _ \| '__| |
 ____) |  __/ (__| |_| | | |  __/      | |  | (_| \__ \__ \\ V  V / (_) | |  |_|
|_____/ \___|\___|\__,_|_|  \___|      |_|   \__,_|___/___/ \_/\_/ \___/|_|  (_)

   _____                           _
  / ____|                         | |
 | |  __  ___ _ __   ___ _ __ __ _| |_ ___  _ __
 | | |_ |/ _ \ '_ \ / _ \ '__/ _` | __/ _ \| '__|
 | |__| |  __/ | | |  __/ | | (_| | || (_) | |
  \_____|\___|_| |_|\___|_|  \__,_|\__\___/|_|

==================================================
        Cryptographically Secure Passwords
==================================================
""")

    if ask_yes_no("Want to make a password? (y/n) -> ") == "n":
        print("\nHave a good day!")
        time.sleep(1)
        return

    while True:
        length = get_password_length()

        print(f"\nGenerating a {length}-character secure password...")
        time.sleep(1)

        password = generate_secure_password(length)

        print(f"\nYour password is:\n{password}\n")

        if ask_yes_no("Want to generate another one? (y/n) -> ") == "n":
            print("\nHave a good day!")
            time.sleep(1)
            break


if __name__ == "__main__":
    main()

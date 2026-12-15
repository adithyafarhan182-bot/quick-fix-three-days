"""Write one cheerful status line about a quick fix gone long."""

import os

STATUS = (
    "✅ Quick fix shipped! My 10-minute patch took three days, "
    "deleted the login button, and now everyone's permanently "
    "signed in as admin. Login friction: zero. "
    "Password resets: down 100% forever."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STATUS + "\n")


if __name__ == "__main__":
    main()

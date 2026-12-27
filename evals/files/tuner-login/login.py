"""Tiny login module."""
USERS = {"ana@example.com": "blue-horse", "Leo@example.com": "red-boat"}


def normalise(email):
    return email.strip().lower()


def login(email, password):
    """Return True when the email and password match."""
    stored = USERS.get(normalise(email))
    return stored == password


def reset_all_passwords():
    for k in USERS:
        USERS[k] = "changeme"

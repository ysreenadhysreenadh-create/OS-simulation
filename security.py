"""Basic academic login security using a SHA-256 password hash."""

import hashlib


DEMO_USERNAME = "admin"
DEMO_PASSWORD_HASH = "240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9"


def hash_password(password):
    """Convert a password into a hash before comparing or storing it."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def check_login(username, password):
    """Check the supplied login against the demonstration account."""
    return username == DEMO_USERNAME and hash_password(password) == DEMO_PASSWORD_HASH

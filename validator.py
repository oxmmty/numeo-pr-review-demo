"""User input validators for signup forms."""
import re

EMAIL_RE = re.compile(r"^[\w.+-]+@[\w.-]+\.\w+$")


def validate_email(email: str) -> bool:
    """Return True when the email matches a basic RFC pattern."""
    return bool(EMAIL_RE.match(email))


def validate_username(username: str) -> bool:
    """Username: 3-20 chars, alphanumeric or underscore."""
    if len(username) < 3 or len(username) > 20:
        return False
    return all(c.isalnum() or c == "_" for c in username)


def validate_password(password: str) -> bool:
    """Password: at least 8 chars, contains upper, lower, digit."""
    if len(password) < 8:
        return False
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    return has_upper and has_lower and has_digit


def validate_phone(p):
    """Phone: optional leading +, then 7-15 digits."""
    if not isinstance(p, str):
        return False
    return bool(re.match(r"^\+?[0-9]{7,15}$", p))

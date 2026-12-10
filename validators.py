from datetime import datetime


def validate_text(value, field):
    value = value.strip()

    if not value:
        raise ValueError(f"{field} cannot be empty.")

    return value


def validate_amount(value, field):
    try:
        amount = float(value)
    except (ValueError, TypeError):
        raise ValueError(f"{field} must be a valid number.")

    if amount <= 0:
        raise ValueError(f"{field} must be greater than zero.")

    return round(amount, 2)


def validate_date(value, field="Date"):
    try:
        parsed = datetime.strptime(value, "%Y-%m-%d")
        return parsed.strftime("%Y-%m-%d")
    except ValueError:
        raise ValueError(f"{field} must use YYYY-MM-DD format.")


def validate_month(value):
    try:
        parsed = datetime.strptime(value, "%Y-%m")
        return parsed.strftime("%Y-%m")
    except ValueError:
        raise ValueError("Month must use YYYY-MM format.")


def validate_status(value):
    allowed = ["Active", "Completed"]

    value = value.strip().title()

    if value not in allowed:
        raise ValueError("Status must be Active or Completed.")

    return value

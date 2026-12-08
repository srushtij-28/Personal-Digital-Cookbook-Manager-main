def validate_text(value, field):
    value = value.strip()

    if not value:
        raise ValueError(f"{field} cannot be empty.")

    return value


def validate_positive_integer(value, field):
    try:
        number = int(value)

        if number <= 0:
            raise ValueError

        return number

    except ValueError:
        raise ValueError(f"{field} must be a positive integer.")


def validate_category(value):
    allowed = [
        "Breakfast",
        "Lunch",
        "Dinner",
        "Snacks",
        "Dessert",
        "Beverages",
        "Other"
    ]

    for category in allowed:
        if value.strip().lower() == category.lower():
            return category

    raise ValueError(
        "Choose Breakfast, Lunch, Dinner, Snacks, "
        "Dessert, Beverages, or Other."
    )


def validate_quantity(value):
    try:
        quantity = float(value)

        if quantity <= 0:
            raise ValueError

        return quantity

    except ValueError:
        raise ValueError("Quantity must be greater than zero.")

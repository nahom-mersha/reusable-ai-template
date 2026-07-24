def calculate_mean(values: list[float]) -> float:
    """Calculate the arithmetic mean of a non-empty list."""

    if not values:
        raise ValueError("Values cannot be empty.")

    return sum(values) / len(values)
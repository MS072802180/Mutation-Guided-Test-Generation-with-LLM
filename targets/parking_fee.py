"""Parking garage fee rules (boundary-heavy function)."""


def parking_fee(minutes: int, is_member: bool = False, overnight: bool = False) -> float:
    """Fee in dollars for one stay.

    - minutes must be >= 0, otherwise ValueError.
    - The first 15 minutes are free.
    - Otherwise $3.00 for each started hour (61 minutes = 2 hours).
    - The daily maximum is $20.00 per started 24-hour period.
    - An overnight stay adds a flat $10.00 surcharge after the daily maximum.
    - Members get 25% off the final amount.
    The result is rounded to cents.
    """
    if minutes < 0:
        raise ValueError("minutes must be >= 0")
    if minutes <= 15:
        fee = 0.0
    else:
        hours = (minutes + 59) // 60
        days = (minutes + 1439) // 1440
        fee = min(hours * 3.0, days * 20.0)
    if overnight:
        fee += 10.0
    if is_member:
        fee *= 0.75
    return round(fee, 2)

"""NextDate problem (Jorgensen & DeVries, Software Testing: A Craftsman's Approach)."""


def is_leap(year: int) -> bool:
    """Gregorian leap-year rule."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def next_date(month: int, day: int, year: int) -> str:
    """Return the calendar date after (month, day, year) as 'MM/DD/YYYY'.

    Raises ValueError for an invalid month (not 1-12), an invalid day
    (not 1-31), or a day that does not exist in the given month and year.
    """
    if month < 1 or month > 12:
        raise ValueError("Invalid month")
    if day < 1 or day > 31:
        raise ValueError("Invalid day")
    days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap(year):
        days_in_month[2] = 29
    if day > days_in_month[month]:
        raise ValueError("Invalid day for month")
    day += 1
    if day > days_in_month[month]:
        day = 1
        month += 1
        if month > 12:
            month = 1
            year += 1
    return f"{month:02d}/{day:02d}/{year}"

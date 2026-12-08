"""Commission problem (Jorgensen & DeVries, Software Testing: A Craftsman's Approach).

A salesperson sells locks ($45), stocks ($30) and barrels ($25).
Commission is 10% on the first $1000 of sales, 15% on the next $800,
and 20% on any sales above $1800.
"""

LOCK_PRICE = 45
STOCK_PRICE = 30
BARREL_PRICE = 25


def sales_total(locks: int, stocks: int, barrels: int) -> int:
    """Total dollar sales for the given quantities."""
    return locks * LOCK_PRICE + stocks * STOCK_PRICE + barrels * BARREL_PRICE


def commission(locks: int, stocks: int, barrels: int) -> float:
    """Commission in dollars, rounded to 2 decimals.

    Valid ranges: 1 <= locks <= 70, 1 <= stocks <= 80, 1 <= barrels <= 90.
    Raises ValueError for any quantity outside its range.
    """
    if not 1 <= locks <= 70:
        raise ValueError("locks out of range")
    if not 1 <= stocks <= 80:
        raise ValueError("stocks out of range")
    if not 1 <= barrels <= 90:
        raise ValueError("barrels out of range")
    sales = sales_total(locks, stocks, barrels)
    if sales > 1800:
        result = 0.10 * 1000 + 0.15 * 800 + 0.20 * (sales - 1800)
    elif sales > 1000:
        result = 0.10 * 1000 + 0.15 * (sales - 1000)
    else:
        result = 0.10 * sales
    return round(result, 2)

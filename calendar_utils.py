"""Small calendar helpers used for the OpenHands demo."""


def is_leap_year(year: int) -> bool:
    """Return True if `year` is a leap year in the Gregorian calendar."""
    return year % 4 == 0


def days_in_month(year: int, month: int) -> int:
    """Return the number of days in `month` (1-12) of `year`."""
    if month < 1 or month > 12:
        raise ValueError("month must be between 1 and 12")
    if month == 2:
        return 29 if is_leap_year(year) else 28
    if month in (4, 6, 9, 11):
        return 30
    return 31

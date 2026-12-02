import pytest

from calendar_utils import days_in_month, is_leap_year


@pytest.mark.parametrize(
    "year, expected",
    [
        (2024, True),   # divisible by 4
        (2023, False),  # not divisible by 4
        (2000, True),   # divisible by 400
        (1900, False),  # divisible by 100 but not 400
        (2100, False),  # divisible by 100 but not 400
    ],
)
def test_is_leap_year(year, expected):
    assert is_leap_year(year) == expected


def test_february_days():
    assert days_in_month(2024, 2) == 29
    assert days_in_month(1900, 2) == 28


def test_other_months():
    assert days_in_month(2023, 4) == 30
    assert days_in_month(2023, 12) == 31


def test_invalid_month():
    with pytest.raises(ValueError):
        days_in_month(2023, 13)

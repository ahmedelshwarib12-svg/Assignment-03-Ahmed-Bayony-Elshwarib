import datetime

import pytest

from seasons import get_birthday, minutes_since, to_words


def test_minutes_since_common_year():
    # 2023 is not a leap year, so it has 365 days.
    assert minutes_since(datetime.date(2023, 1, 1), datetime.date(2024, 1, 1)) == 365 * 24 * 60


def test_minutes_since_leap_year():
    # 2024 is a leap year, so it has 366 days.
    assert minutes_since(datetime.date(2024, 1, 1), datetime.date(2025, 1, 1)) == 366 * 24 * 60


def test_minutes_since_multiple_years_with_leap_year():
    # 1999 through 2001 contains one leap year (2000), so 365 + 366 + 365 days.
    assert minutes_since(datetime.date(1999, 1, 1), datetime.date(2002, 1, 1)) == 1096 * 24 * 60


def test_minutes_since_same_day():
    assert minutes_since(datetime.date(2020, 5, 5), datetime.date(2020, 5, 5)) == 0


def test_minutes_since_defaults_to_today():
    assert minutes_since(datetime.date.today()) == 0


def test_to_words_small_numbers():
    assert to_words(0) == "Zero"
    assert to_words(1) == "One"
    assert to_words(101) == "One hundred one"


def test_to_words_omits_and():
    assert "and" not in to_words(123456)
    assert "and" not in to_words(101)


def test_to_words_large_number():
    assert to_words(525600) == "Five hundred twenty-five thousand, six hundred"


def test_to_words_omits_and():
    assert "and" not in to_words(123456).split()
    assert "and" not in to_words(101).split()


def test_get_birthday_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2000-01-01")
    assert get_birthday() == datetime.date(2000, 1, 1)


def test_get_birthday_strips_whitespace(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "  2000-01-01  ")
    assert get_birthday() == datetime.date(2000, 1, 1)


@pytest.mark.parametrize("bad", ["2000-1-1", "01-01-2000", "January 1, 2000", "2000/01/01", "", "2999-01-01"])
def test_get_birthday_invalid(monkeypatch, bad):
    monkeypatch.setattr("builtins.input", lambda _: bad)
    with pytest.raises(SystemExit):
        get_birthday()

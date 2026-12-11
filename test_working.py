import pytest

from working import convert


def test_all_formats():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5:00 PM") == "09:00 to 17:00"


def test_minutes_preserved():
    assert convert("8:30 AM to 4:45 PM") == "08:30 to 16:45"
    assert convert("7:15 AM to 3:05 PM") == "07:15 to 15:05"


def test_noon_and_midnight():
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"
    assert convert("12:00 PM to 12:00 AM") == "12:00 to 00:00"
    assert convert("12:30 AM to 12:30 PM") == "00:30 to 12:30"
    assert convert("12 PM to 1 PM") == "12:00 to 13:00"


def test_overnight_and_long_hours():
    assert convert("5:00 PM to 9:00 AM") == "17:00 to 09:00"
    assert convert("10 PM to 6 AM") == "22:00 to 06:00"
    assert convert("11 AM to 11 PM") == "11:00 to 23:00"


def test_invalid_format():
    with pytest.raises(ValueError):
        convert("9:00 AM - 5:00 PM")
    with pytest.raises(ValueError):
        convert("9:00 AM to 5:00")
    with pytest.raises(ValueError):
        convert("9:00AM to 5:00PM")
    with pytest.raises(ValueError):
        convert("9:00 am to 5:00 pm")
    with pytest.raises(ValueError):
        convert("9:00 a.m. to 5:00 p.m.")
    with pytest.raises(ValueError):
        convert("09:00 to 17:00")
    with pytest.raises(ValueError):
        convert("9:00 AM 5:00 PM")
    with pytest.raises(ValueError):
        convert("")
    with pytest.raises(ValueError):
        convert("nine to five")


def test_invalid_hour():
    with pytest.raises(ValueError):
        convert("13:00 PM to 5:00 PM")
    with pytest.raises(ValueError):
        convert("0 AM to 5 PM")
    with pytest.raises(ValueError):
        convert("9 AM to 13 PM")


def test_invalid_minute():
    with pytest.raises(ValueError):
        convert("12:60 AM to 5:00 PM")
    with pytest.raises(ValueError):
        convert("9:00 AM to 5:99 PM")

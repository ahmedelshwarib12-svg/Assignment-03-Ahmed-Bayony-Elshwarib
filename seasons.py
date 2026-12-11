import datetime
import sys

import inflect


def main():
    birthday = get_birthday()
    minutes = minutes_since(birthday)
    print(f"{to_words(minutes)} minutes")


def get_birthday():
    birthday = input("Date of birth: ").strip()
    try:
        parsed = datetime.datetime.strptime(birthday, "%Y-%m-%d").date()
    except ValueError:
        sys.exit("Invalid date")
    # Reject inputs like "2000-1-1" that strptime accepts but aren't YYYY-MM-DD,
    # and birthdays that haven't happened yet.
    if parsed.isoformat() != birthday or parsed > datetime.date.today():
        sys.exit("Invalid date")
    return parsed


def minutes_since(birthday, today=None):
    if today is None:
        today = datetime.date.today()
    # Both dates are treated as midnight, so the difference is a whole number of days.
    return (today - birthday).days * 24 * 60


def to_words(n):
    p = inflect.engine()
    words = p.number_to_words(n, andword="", comma=",")
    # Collapse extra spaces left by dropping "and", then capitalize the first letter.
    words = " ".join(words.split())
    return words[:1].upper() + words[1:]


if __name__ == "__main__":
    main()
